"""
Single-command test runner for the IncidentDesk playground.
Usage:
    python test_runner.py
"""
import os
import sys

def run():
    # Ensure current directory is in sys.path
    curr_dir = os.path.dirname(os.path.abspath(__file__))
    if curr_dir not in sys.path:
        sys.path.insert(0, curr_dir)

    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'playground_project.settings')
    import django
    django.setup()
    
    from django.test.runner import DiscoverRunner
    test_runner = DiscoverRunner(verbosity=2, interactive=False)
    failures = test_runner.run_tests(['tickets.tests'])
    
    print("\n" + "=" * 60)
    if failures:
        print(f"[-] {failures} TEST(S) FAILED. Inspect the assertion errors above for clues!")
    else:
        print("[+] ALL TESTS PASSED! Outstanding engineering work!")
    print("=" * 60 + "\n")
    sys.exit(bool(failures))

if __name__ == '__main__':
    run()
