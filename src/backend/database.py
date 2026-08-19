"""MongoDB configuration and seed data for the saree shop."""

from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["saree_shop"]
sarees_collection = db["sarees"]
orders_collection = db["orders"]


def init_database():
    """Initialize sample sarees when the collection is empty."""
    if sarees_collection.count_documents({}) == 0:
        sarees_collection.insert_many(initial_sarees)


initial_sarees = [
    {
        "_id": "banarasi-silk-gold-zari",
        "name": "Banarasi Silk - Gold Zari",
        "description": "Luxurious Varanasi weave with rich zari pallu for weddings.",
        "region": "Uttar Pradesh",
        "fabric": "Silk",
        "occasion": "Wedding",
        "price_inr": 12999,
        "stock": 12,
    },
    {
        "_id": "kanjivaram-temple-border",
        "name": "Kanjivaram Temple Border",
        "description": "Classic Tamil Nadu bridal saree with contrast temple border.",
        "region": "Tamil Nadu",
        "fabric": "Silk",
        "occasion": "Wedding",
        "price_inr": 14999,
        "stock": 9,
    },
    {
        "_id": "paithani-peacock-motif",
        "name": "Paithani Peacock Motif",
        "description": "Maharashtrian handloom with peacock pallu and vibrant hues.",
        "region": "Maharashtra",
        "fabric": "Silk",
        "occasion": "Festive",
        "price_inr": 11999,
        "stock": 10,
    },
    {
        "_id": "chanderi-lightweight-pastel",
        "name": "Chanderi Lightweight Pastel",
        "description": "Elegant and airy Chanderi suitable for office and gatherings.",
        "region": "Madhya Pradesh",
        "fabric": "Silk Cotton",
        "occasion": "Office Wear",
        "price_inr": 4599,
        "stock": 20,
    },
    {
        "_id": "bandhani-gharchola-red",
        "name": "Bandhani Gharchola Red",
        "description": "Traditional Gujarati tie-dye gharchola with zari checks.",
        "region": "Gujarat",
        "fabric": "Georgette",
        "occasion": "Wedding",
        "price_inr": 7999,
        "stock": 14,
    },
    {
        "_id": "patola-double-ikat",
        "name": "Patola Double Ikat",
        "description": "Intricate Patan Patola inspired geometric masterpiece.",
        "region": "Gujarat",
        "fabric": "Silk",
        "occasion": "Festive",
        "price_inr": 18999,
        "stock": 6,
    },
    {
        "_id": "sambalpuri-ikat-black-red",
        "name": "Sambalpuri Ikat Black-Red",
        "description": "Handwoven Odisha ikat with timeless monochrome palette.",
        "region": "Odisha",
        "fabric": "Cotton",
        "occasion": "Casual",
        "price_inr": 3999,
        "stock": 22,
    },
    {
        "_id": "tant-bengal-white-red",
        "name": "Bengal Tant White-Red",
        "description": "Breathable Bengal tant for everyday elegance.",
        "region": "West Bengal",
        "fabric": "Cotton",
        "occasion": "Casual",
        "price_inr": 2799,
        "stock": 28,
    },
    {
        "_id": "kota-doria-zari-checks",
        "name": "Kota Doria Zari Checks",
        "description": "Rajasthan weave with signature khat pattern and soft drape.",
        "region": "Rajasthan",
        "fabric": "Cotton Silk",
        "occasion": "Office Wear",
        "price_inr": 3499,
        "stock": 18,
    },
    {
        "_id": "mysore-crepe-silk-plain",
        "name": "Mysore Crepe Silk Plain",
        "description": "Minimal and graceful Karnataka silk with gold edge.",
        "region": "Karnataka",
        "fabric": "Silk",
        "occasion": "Party",
        "price_inr": 6999,
        "stock": 15,
    },
    {
        "_id": "maheshwari-reversible-border",
        "name": "Maheshwari Reversible Border",
        "description": "Iconic reversible border and striped pallu from Maheshwar.",
        "region": "Madhya Pradesh",
        "fabric": "Silk Cotton",
        "occasion": "Festive",
        "price_inr": 5299,
        "stock": 17,
    },
    {
        "_id": "organza-floral-handpainted",
        "name": "Organza Floral Handpainted",
        "description": "Lightweight contemporary saree with handpainted flowers.",
        "region": "Pan India",
        "fabric": "Organza",
        "occasion": "Party",
        "price_inr": 5999,
        "stock": 13,
    },
]
