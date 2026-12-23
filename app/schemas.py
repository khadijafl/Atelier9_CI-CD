"""Schéma Pydantic des caractéristiques d'un logement."""
from pydantic import BaseModel, ConfigDict, Field, field_validator

# Quartiers réellement présents dans data/raw/house_prices.csv (atelier 7)
ALLOWED_NEIGHBORHOODS = ("Ain Sebaa", "Centre", "Maarif", "Sidi Maarouf")
_NEIGHBORHOOD_INDEX = {name.casefold(): name for name in ALLOWED_NEIGHBORHOODS}


class HouseFeatures(BaseModel):
    """Caractéristiques extraites. None = information absente, jamais inventée."""

    model_config = ConfigDict(extra="forbid")

    area_m2: float | None = Field(default=None, gt=0)
    bedrooms: int | None = Field(default=None, ge=0, le=20)
    bathrooms: int | None = Field(default=None, ge=0, le=20)
    age_years: float | None = Field(default=None, ge=0, le=200)
    distance_center_km: float | None = Field(default=None, ge=0)
    neighborhood: str | None = None

    @field_validator("neighborhood")
    @classmethod
    def quartier_connu_du_modele(cls, value: str | None) -> str | None:
        """Une chaîne valide n'est pas forcément un quartier vu à l'entraînement."""
        if value is None:
            return None
        key = " ".join(str(value).strip().split()).casefold()
        if key not in _NEIGHBORHOOD_INDEX:
            allowed = ", ".join(ALLOWED_NEIGHBORHOODS)
            raise ValueError(f"quartier inconnu : {value!r}. Autorisés : {allowed}")
        return _NEIGHBORHOOD_INDEX[key]
