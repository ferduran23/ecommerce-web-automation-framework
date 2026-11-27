from pages.register_page import RegisterPage


def test_registration_form_shows_required_field_errors(driver, config):
    register = RegisterPage(driver, config["timeout"]).load(config["base_url"])
    register.submit_empty_form()

    errors = register.validation_messages()
    assert errors, "Expected validation messages after submitting the empty registration form."
