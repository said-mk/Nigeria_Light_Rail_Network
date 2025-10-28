# Define city coordinates manually based on visual map positioning (Nigeria_map.png)
city_coords = {
    "Abuja": (229, 263),
    "Kaduna": (259, 178),
    "Enugu": (241, 376),
    "Kano": (296, 113),
    "Edo": (163, 380),
    "Bauchi": (356, 178),
    "Ondo": (119, 357),
    "Rivers": (218, 469),
    "Lagos": (47, 376),
    "Borno": (506, 106)
}

# Station data
stations_data = {
    "Lagos": ["LA1", "LA2", "LA3"],
    "Ondo": ["OD1", "OD2", "OD3"],
    "Edo": ["ED1", "ED2", "ED3"],
    "Kano": ["KN1", "KN2", "KN3"],
    "Abuja": ["FC1", "FC2", "FC3"],
    "Rivers": ["RV1", "RV2", "RV3"],
    "Kaduna": ["KD1", "KD2", "KD3"],
    "Enugu": ["EN1", "EN2", "EN3"],
    "Borno": ["BO1", "BO2", "BO3"],
    "Bauchi": ["BA1", "BA2", "BA3"],
}

# station routes in order
route = ["Lagos", "Ondo", "Edo", "Rivers", "Enugu", "Abuja", "Kaduna", "Kano", "Bauchi", "Borno"]
# Distances between consecutive cities in km; used as graph weight
distances = [309, 150, 342, 230, 394, 198, 236, 294, 451] 

