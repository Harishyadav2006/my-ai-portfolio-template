# Test Log

Run date: generated with the project package. Re-run `pytest -q` in your environment before submission.

| # | Test input / scenario | Expected result | Result |
|---|---|---|---|
| 1 | Valid CSV with 250 rows | Loads successfully | PASS (automated unit tests) |
| 2 | Empty CSV/dataframe | Clear validation error | PASS (automated unit tests) |
| 3 | Missing required column | Clear validation error | PASS (automated unit tests) |
| 4 | Invalid date | Clear validation error | PASS (automated unit tests) |
| 5 | Invalid numeric value | Clear validation error | PASS (automated unit tests) |
| 6 | Duplicate date/symbol | Clear validation error | PASS (automated unit tests) |
| 7 | Valid stock analysis | Returns, moving average and statistics calculated | PASS (automated unit tests) |
| 8 | Date range with no trading days | Empty result handled | PASS (automated unit tests) |
| 9 | Sudden 50% split-like price drop | Large negative return remains visible; no silent adjustment | PASS (automated unit tests) |
| 10 | AI response containing prohibited wording | Response rejected | PASS (automated unit tests) |
| 11 | Empty AI response | Response rejected | PASS (automated unit tests) |
| 12 | Numeric claim in AI narrative | Response rejected; statistics table remains numeric source | PASS (automated unit tests) |
| 13 | Two-symbol comparison | Two rows of comparison statistics | PASS (automated unit tests) |

## Prompt improvement
The improved prompt adds an explicit no-numbers rule and requires use of verified statistics only. The live Groq comparison is **not yet run** because it requires a configured API key. Compare baseline and improved prompts on identical inputs before claiming measured improvement.


## Automated test run
```text
[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[32m.[0m[33m                                                            [100%][0m
[33m=============================== warnings summary ===============================[0m
tests/test_data_validation.py::test_invalid_date_fails
  /mnt/data/stock-price-trend-narrator/tests/test_data_validation.py:22: FutureWarning: Setting an item of incompatible dtype is deprecated and will raise an error in a future version of pandas. Value 'not-a-date' has dtype incompatible with datetime64[ns], please explicitly cast to a compatible dtype first.
    df.loc[0, "date"] = "not-a-date"

tests/test_data_validation.py::test_invalid_date_fails
  /mnt/data/stock-price-trend-narrator/src/data_loader.py:24: UserWarning: Could not infer format, so each element will be parsed individually, falling back to `dateutil`. To ensure parsing is consistent and as-expected, please specify a format.
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

tests/test_data_validation.py::test_invalid_numeric_fails
  /mnt/data/stock-price-trend-narrator/tests/test_data_validation.py:28: FutureWarning: Setting an item of incompatible dtype is deprecated and will raise an error in a future version of pandas. Value 'not-number' has dtype incompatible with float64, please explicitly cast to a compatible dtype first.
    df.loc[0, "close"] = "not-number"

-- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
[33m[32m13 passed[0m, [33m[1m3 warnings[0m[33m in 0.15s[0m[0m
Spreadsheet runtime warmup failed during python startup
Traceback (most recent call last):
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/patches/warm_spreadsheet_runtime_on_startup.py", line 26, in warm_spreadsheet_runtime_on_startup
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 785, in warm_spreadsheet_runtime
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 718, in _warm_feature_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/spreadsheet_warmup.py", line 509, in _warm_drawing_and_image_flows
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/generated/interface/models.py", line 32861, in bring_to_front
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/remote.py", line 764, in __call__
  File "/tmp/tmp.QlpUkOUI9D/artifact_tool_v2-2.8.66/artifact_tool/rpc/client.py", line 175, in call
artifact_tool.rpc.client.RemoteError: Element ordering requires an owning element collection.
```
