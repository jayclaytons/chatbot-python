from deep_translator import GoogleTranslator
def translate(text, target="bn"):
    return GoogleTranslator(source="auto", target=target).translate(text)
print(translate("Hello, how are you?"))
