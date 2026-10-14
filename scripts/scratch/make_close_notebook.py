import json

notebook = {
    "cells": [
        {
            "cell_type": "markdown",
            "metadata": {},
            "source": [
                "# Close API Challenge: `buildwithus` Solver\n",
                "\n",
                "This notebook computes the keyed **BLAKE2b** hashes for the Close engineering screening puzzle at `https://api.close.com/buildwithus/` and retrieves your **Verification ID**.\n",
                "\n",
                "### Instructions:\n",
                "1. Open [https://api.close.com/buildwithus/](https://api.close.com/buildwithus/) in your browser.\n",
                "2. Copy the entire JSON response string.\n",
                "3. Paste it into the `raw_input_str` variable in **Cell 1**.\n",
                "4. Run the cells in order to generate the hashes and receive your live **Verification ID**."
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Cell 1: Paste the JSON response string from https://api.close.com/buildwithus/ between the triple quotes below:\n",
                "raw_input_str = \"\"\"\n",
                "{\n",
                "  \"traits\": [\"Craftsman\", \"Pragmatic\", \"Curious\", \"Methodical\", \"Driven\", \"Collaborator\"],\n",
                "  \"key\": \"Close-6aad41db\",\n",
                "  \"meta\": {\n",
                "    \"description\": \"Enclosed are some traits that Joe believes great engineers exhibit. Using the included UTF-8 key, construct a JSON array using the lowercase hex digest of the blake2b hash for each trait (digest size=64). POST this bare array back to this endpoint. Example array: [\\\"1f9ec19c7...57fd27e5\\\", \\\"79c72b47088...bf13026c\\\", ...] If the hashes are correct you will get a Verification ID you should include in your application. 400 responses indicate a problem with the hashes in your array. Note, the key rotates each day around midnight EST.\"\n",
                "  }\n",
                "}\n",
                "\"\"\"\n",
                "print(\"JSON string loaded successfully.\")"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Cell 2: Parse traits & key, then compute the keyed BLAKE2b hashes (digest_size=64)\n",
                "import json\n",
                "import hashlib\n",
                "\n",
                "# Parse input JSON\n",
                "data = json.loads(raw_input_str.strip())\n",
                "traits = data[\"traits\"]\n",
                "key = data[\"key\"].encode(\"utf-8\")\n",
                "\n",
                "print(f\"Loaded {len(traits)} traits: {traits}\")\n",
                "print(f\"Key: {data['key']}\")\n",
                "\n",
                "# Compute keyed BLAKE2b with digest_size=64 (512-bit) in lowercase hex\n",
                "hashed_array = []\n",
                "for trait in traits:\n",
                "    h = hashlib.blake2b(trait.encode(\"utf-8\"), key=key, digest_size=64)\n",
                "    hashed_array.append(h.hexdigest().lower())\n",
                "\n",
                "print(\"\\nComputed Hashes:\")\n",
                "for trait, h in zip(traits, hashed_array):\n",
                "    print(f\"  {trait:14s} -> {h[:16]}...{h[-16:]}\")\n",
                "\n",
                "print(f\"\\nPayload ready with {len(hashed_array)} items.\")"
            ]
        },
        {
            "cell_type": "code",
            "execution_count": None,
            "metadata": {},
            "outputs": [],
            "source": [
                "# Cell 3: POST the bare array to Close API and get your Verification ID\n",
                "import urllib.request\n",
                "\n",
                "endpoint_url = \"https://api.close.com/buildwithus/\"\n",
                "payload_bytes = json.dumps(hashed_array).encode(\"utf-8\")\n",
                "\n",
                "req = urllib.request.Request(\n",
                "    endpoint_url,\n",
                "    data=payload_bytes,\n",
                "    headers={\n",
                "        \"Content-Type\": \"application/json\",\n",
                "        \"User-Agent\": \"Mozilla/5.0\"\n",
                "    }\n",
                ")\n",
                "\n",
                "try:\n",
                "    with urllib.request.urlopen(req) as resp:\n",
                "        result = resp.read().decode(\"utf-8\")\n",
                "        print(\"=\" * 60)\n",
                "        print(\"RESULT FROM CLOSE API:\")\n",
                "        print(\"=\" * 60)\n",
                "        print(result.strip())\n",
                "        print(\"=\" * 60)\n",
                "except urllib.error.HTTPError as e:\n",
                "    print(f\"HTTP Error {e.code}: {e.read().decode('utf-8')}\")\n",
                "except Exception as e:\n",
                "    print(f\"Error: {e}\")"
            ]
        }
    ],
    "metadata": {
        "language_info": {
            "name": "python",
            "version": "3"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 2
}

output_path = r"Resumes\4\close\close_buildwithus_solver.ipynb"
with open(output_path, "w", encoding="utf-8") as f:
    json.dump(notebook, f, indent=2)

print("Successfully written:", output_path)
