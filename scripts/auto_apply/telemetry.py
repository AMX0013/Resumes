"""OpenTelemetry for the apply engine.

The engine's spans continue the trace the job-apply service started for the application: the service passes the trace
context in the TRACEPARENT environment variable, so one application reads as one trace from queue to form submit. Spans
and metrics go to the OpenTelemetry collector (OTEL_EXPORTER_OTLP_ENDPOINT, default http://127.0.0.1:4318).

say() prints a line as before and also records it as an event on the current span, so the trace carries the same log.
"""

import os

from opentelemetry import metrics, propagate, trace
from opentelemetry.exporter.otlp.proto.http.metric_exporter import OTLPMetricExporter
from opentelemetry.exporter.otlp.proto.http.trace_exporter import OTLPSpanExporter
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

SERVICE = "job-apply-engine"
_ENDPOINT = os.environ.get("OTEL_EXPORTER_OTLP_ENDPOINT", "http://127.0.0.1:4318").rstrip("/")
_tracer_provider: TracerProvider | None = None
_meter_provider: MeterProvider | None = None
_instruments: dict | None = None


def setup() -> None:
    """Installs the trace and metric exporters. Call once, first thing in the engine's process."""
    global _tracer_provider, _meter_provider
    resource = Resource.create({"service.name": SERVICE})
    _tracer_provider = TracerProvider(resource=resource)
    _tracer_provider.add_span_processor(BatchSpanProcessor(OTLPSpanExporter(endpoint=f"{_ENDPOINT}/v1/traces")))
    trace.set_tracer_provider(_tracer_provider)
    reader = PeriodicExportingMetricReader(
        OTLPMetricExporter(endpoint=f"{_ENDPOINT}/v1/metrics"), export_interval_millis=10000
    )
    _meter_provider = MeterProvider(resource=resource, metric_readers=[reader])
    metrics.set_meter_provider(_meter_provider)


def shutdown() -> None:
    """Sends everything still buffered. Call before the process exits, or the last spans are lost."""
    if _tracer_provider is not None:
        _tracer_provider.shutdown()
    if _meter_provider is not None:
        _meter_provider.shutdown()


def tracer() -> trace.Tracer:
    return trace.get_tracer(SERVICE)


def instruments() -> dict:
    """The engine's metrics, created on first use."""
    global _instruments
    if _instruments is None:
        meter = metrics.get_meter(SERVICE)
        _instruments = {
            "model_seconds": meter.create_histogram("job_apply.engine.model.duration", unit="s",
                                                    description="Local model call time, by model and outcome"),
            "claude_seconds": meter.create_histogram("job_apply.engine.claude.duration", unit="s",
                                                     description="Claude Code call time, by purpose and outcome"),
            "steps": meter.create_counter("job_apply.engine.steps", description="Form steps taken"),
            "code_wait_seconds": meter.create_histogram("job_apply.engine.code.wait.duration", unit="s",
                                                        description="Time spent waiting for a verification code"),
            "outcomes": meter.create_counter("job_apply.engine.outcomes", description="Engine outcomes, by status"),
            "terms": meter.create_counter("job_apply.engine.terms", description="Terms and consent acceptance, by layer and outcome"),
        }
    return _instruments


def parent_context():
    """The trace context the service handed to this process, or an empty context when none was given."""
    carrier = {}
    for key in ("TRACEPARENT", "TRACESTATE"):
        value = os.environ.get(key)
        if value:
            carrier[key.lower()] = value
    return propagate.extract(carrier)


def outgoing_headers(headers: dict | None = None) -> dict:
    """Adds the current trace context to an outgoing HTTP request's headers, so the service continues the trace."""
    carrier: dict = {}
    propagate.inject(carrier)
    return {**(headers or {}), **carrier}


def say(message: str) -> None:
    """Prints a log line, and records it on the current span so it appears in the trace."""
    print(message, flush=True)
    trace.get_current_span().add_event("log", {"message": message[:500]})
