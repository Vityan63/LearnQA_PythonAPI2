class TestPhrase:
    def test_phrase_length(self):
        phrase = input("Set a phrase: ...")
        assert len(phrase) < 15, "Phrase has 15 or more symbols"