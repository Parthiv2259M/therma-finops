# run_tests.bat
@echo off
python -m unittest test_uri_engine -v
python -m unittest test_spot_price_feed -v
pause
