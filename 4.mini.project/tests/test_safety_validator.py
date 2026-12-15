from src.safety_validator import validate_ai_output

def test_safe_narrative_passes():
    assert validate_ai_output("The historical pattern was uneven and volatility was elevated.")[0]

def test_prohibited_advice_word_is_rejected():
    assert not validate_ai_output("This stock is a buy.")[0]

def test_numeric_narrative_is_rejected():
    assert not validate_ai_output("The price changed by 12%.")[0]
