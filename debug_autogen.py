import sys
import os
print(f"Python: {sys.executable}")
try:
    import autogen
    print(f"Success! Version: {autogen.__version__}")
except ImportError as e:
    print(f"Import Failed: {e}")
    # Find site-packages
    sps = [p for p in sys.path if "site-packages" in p]
    if sps:
        sp = sps[-1] # Valid site-packages usually last
        print(f"Scanning {sp} for autogen...")
        found = False
        try:
            for item in os.listdir(sp):
                if "autogen" in item.lower():
                    print(f"Found candidate: {item}")
                    found = True
        except Exception as ex:
            print(f"Scan failed: {ex}")
        
        if not found:
            print("No autogen found in site-packages.")
    else:
        print("No site-packages in path?")
