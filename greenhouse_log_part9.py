# === Stage 9: Теги ===
# Project: GreenhouseLog
from datetime import datetime


class Tag:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Tag({self.name!r})"


class Bed:
    def __init__(self, name, culture, area, planted_on):
        self.name = name
        self.culture = culture
        self.area = area
        self.planted_on = planted_on
        self.tags = []

    def add_tag(self, tag):
        if tag not in self.tags:
            self.tags.append(tag)

    def remove_tag(self, tag):
        if tag in self.tags:
            self.tags.remove(tag)

    def find_tags(self, tag):
        return [t for t in self.tags if t.name == tag]


def main():
    bed = Bed("Рассада", "Томаты", 10.0, datetime.now())
    tag = Tag("рассада")
    bed.add_tag(tag)
    print(bed.tags)
    bed.remove_tag(tag)
    print(bed.tags)
    tag = Tag("рассада")
    bed.add_tag(tag)
    print(bed.find_tags("рассада"))


if __name__ == "__main__":
    main()
