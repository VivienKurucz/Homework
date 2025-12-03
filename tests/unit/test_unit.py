def test_no_exclamation():
    with open("hw.txt", "r", encoding="utf-8") as f:
        for line in f:
            assert "!" not in line, "A fájl felkiáltójelet tartalmaz!"

