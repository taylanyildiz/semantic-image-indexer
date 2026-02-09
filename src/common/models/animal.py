class Animal:
    def __init__(
        self,
        species: str,
        primary_color: str,
        pattern: str,
        ear_tipped: bool,
        collar: bool,
        fur_length: str,
        notable_features: str,
        health_urgency: str,
    ):
        self.species = str(species)
        self.primary_color = str(primary_color)
        self.pattern = str(pattern)
        self.ear_tipped = bool(ear_tipped)
        self.collar = bool(collar)
        self.fur_length = str(fur_length)
        self.notable_features = (
            ", ".join(notable_features)
            if isinstance(notable_features, list)
            else str(notable_features)
        )
        self.health_urgency = str(health_urgency)

    @property
    def description(self) -> str:
        """Embeding için anlamlı bir açıklama metni üretir."""
        return (
            f"A {self.species}, primary color {self.primary_color}, pattern {self.pattern}. "
            f"Features: {self.notable_features}. Fur length: {self.fur_length}. "
            f"Status: collar={self.collar}, ear_tipped={self.ear_tipped}, health={self.health_urgency}."
        )

    def __str__(self) -> str:
        return (
            f"Animal(species={self.species}, primary_color={self.primary_color}, pattern={self.pattern}, "
            f"ear_tipped={self.ear_tipped}, collar={self.collar}, fur_length={self.fur_length}, "
            f"notable_features={self.notable_features}, health_urgency={self.health_urgency})"
        )
