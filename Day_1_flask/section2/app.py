print("\n13. Check the installed Flask version and print it:")
try:
    import flask
    print("Flask version installed:", flask.__version__)
except ImportError:
    print("Flask is not installed.")