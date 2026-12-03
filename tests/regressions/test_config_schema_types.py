from config import ConfigSchema, MitoConfig
def test_unknown_schema_type_reports_error_not_typeerror():
    schema = ConfigSchema()
    schema.add_rule("api.port", rule_type="mapping")
    assert "unsupported schema type mapping" in schema.validate(MitoConfig())[0]
def test_bool_is_not_a_valid_integer_port():
    config = MitoConfig()
    config.api.port = True
    schema = ConfigSchema()
    schema.add_rule("api.port", rule_type="int")
    assert "expected int, got bool" in schema.validate(config)[0]
