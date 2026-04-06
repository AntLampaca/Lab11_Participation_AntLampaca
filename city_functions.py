def city_country(city, country, population=None):
    """
    Returns a String formatted as 'City, Country'. or
    'City, Country - population' if population is provided
    """
    if population:
        return f"{city.title()}, {country.title()} - population {population}"
    else:
        return f"{city.title()}, {country.title()}"