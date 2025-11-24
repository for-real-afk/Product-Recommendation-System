from flask import Flask, render_template_string, request
import re

app = Flask(__name__)

# Simulated product database
PRODUCTS = [
    {
        "id": 1,
        "name": "Wireless Bluetooth Headphones",
        "category": "Electronics",
        "description": "Premium noise-cancelling wireless headphones with 30-hour battery life and superior sound quality"
    },
    {
        "id": 2,
        "name": "Smart Fitness Watch",
        "category": "Electronics",
        "description": "Advanced fitness tracker with heart rate monitor, GPS tracking, and wireless connectivity"
    },
    {
        "id": 3,
        "name": "Portable Bluetooth Speaker",
        "category": "Electronics",
        "description": "Waterproof wireless speaker with exceptional sound quality and 20-hour battery"
    },
    {
        "id": 4,
        "name": "Yoga Mat Premium",
        "category": "Sports",
        "description": "Eco-friendly non-slip yoga mat with extra cushioning for comfort during exercise"
    },
    {
        "id": 5,
        "name": "Running Shoes Pro",
        "category": "Sports",
        "description": "Lightweight running shoes with advanced cushioning and breathable design for optimal performance"
    },
    {
        "id": 6,
        "name": "Leather Laptop Bag",
        "category": "Accessories",
        "description": "Professional genuine leather bag with multiple compartments and padded laptop protection"
    },
    {
        "id": 7,
        "name": "USB-C Hub Adapter",
        "category": "Electronics",
        "description": "Multi-port USB-C adapter with HDMI output, USB ports, and fast charging capability"
    }
]

def extract_keywords(text):
    """Extract keywords from text by removing common words"""
    common_words = {'the', 'a', 'an', 'with', 'and', 'for', 'of', 'in', 'to', 'is', 'on'}
    words = re.findall(r'\b\w+\b', text.lower())
    return set(word for word in words if word not in common_words and len(word) > 2)

def calculate_similarity(product1, product2):
    """Calculate similarity score between two products"""
    # Category match gives higher weight
    category_score = 1.0 if product1['category'] == product2['category'] else 0.0
    
    # Keyword similarity
    keywords1 = extract_keywords(product1['description'] + ' ' + product1['name'])
    keywords2 = extract_keywords(product2['description'] + ' ' + product2['name'])
    
    if not keywords1 or not keywords2:
        keyword_score = 0.0
    else:
        intersection = keywords1.intersection(keywords2)
        union = keywords1.union(keywords2)
        keyword_score = len(intersection) / len(union) if union else 0.0
    
    # Combined score (60% category, 40% keywords)
    return category_score * 0.6 + keyword_score * 0.4

def get_recommendations(product_id, n=3):
    """Get top N recommendations for a given product"""
    target_product = next((p for p in PRODUCTS if p['id'] == product_id), None)
    
    if not target_product:
        return None, []
    
    # Calculate similarity scores for all other products
    scores = []
    for product in PRODUCTS:
        if product['id'] != product_id:
            similarity = calculate_similarity(target_product, product)
            scores.append((product, similarity))
    
    # Sort by similarity score and return top N
    scores.sort(key=lambda x: x[1], reverse=True)
    recommendations = [product for product, score in scores[:n]]
    
    return target_product, recommendations

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Product Recommendation System</title>
    <script src="https://cdn.tailwindcss.com"></script>
</head>
<body class="bg-gradient-to-br from-blue-50 to-indigo-100 min-h-screen py-8 px-4">
    <div class="max-w-6xl mx-auto">
        <div class="text-center mb-8">
            <h1 class="text-4xl font-bold text-gray-800 mb-2">Product Recommendation System</h1>
            <p class="text-gray-600">Select a product to get personalized recommendations</p>
        </div>

        <div class="bg-white rounded-2xl shadow-xl p-6 mb-8">
            <form method="POST" class="space-y-4">
                <div>
                    <label class="block text-sm font-semibold text-gray-700 mb-2">Choose a Product:</label>
                    <select name="product_id" class="w-full px-4 py-3 border-2 border-gray-200 rounded-xl focus:outline-none focus:border-indigo-500 transition-colors">
                        <option value="">-- Select a product --</option>
                        {% for product in products %}
                        <option value="{{ product.id }}" {% if selected_id == product.id %}selected{% endif %}>
                            {{ product.name }} ({{ product.category }})
                        </option>
                        {% endfor %}
                    </select>
                </div>
                <button type="submit" class="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-semibold py-3 px-6 rounded-xl transition-colors shadow-lg hover:shadow-xl">
                    Get Recommendations
                </button>
            </form>
        </div>

        {% if selected_product %}
        <div class="mb-8">
            <h2 class="text-2xl font-bold text-gray-800 mb-4">Selected Product</h2>
            <div class="bg-white rounded-2xl shadow-lg p-6 border-2 border-indigo-500">
                <div class="flex items-start justify-between mb-2">
                    <h3 class="text-xl font-bold text-gray-800">{{ selected_product.name }}</h3>
                    <span class="px-3 py-1 bg-indigo-100 text-indigo-700 rounded-full text-sm font-semibold">
                        {{ selected_product.category }}
                    </span>
                </div>
                <p class="text-gray-600 leading-relaxed">{{ selected_product.description }}</p>
            </div>
        </div>

        {% if recommendations %}
        <div>
            <h2 class="text-2xl font-bold text-gray-800 mb-4">Recommended for You</h2>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
                {% for product in recommendations %}
                <div class="bg-white rounded-2xl shadow-lg p-6 hover:shadow-2xl transition-shadow duration-300 transform hover:-translate-y-1">
                    <div class="flex items-start justify-between mb-3">
                        <h3 class="text-lg font-bold text-gray-800">{{ product.name }}</h3>
                        <span class="px-3 py-1 bg-green-100 text-green-700 rounded-full text-xs font-semibold">
                            {{ product.category }}
                        </span>
                    </div>
                    <p class="text-gray-600 text-sm leading-relaxed mb-4">{{ product.description }}</p>
                    <button class="w-full bg-gray-100 hover:bg-gray-200 text-gray-800 font-semibold py-2 px-4 rounded-lg transition-colors text-sm">
                        View Details
                    </button>
                </div>
                {% endfor %}
            </div>
        </div>
        {% endif %}
        {% endif %}

        {% if error %}
        <div class="bg-red-100 border-l-4 border-red-500 text-red-700 p-4 rounded-lg">
            <p class="font-semibold">{{ error }}</p>
        </div>
        {% endif %}
    </div>
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def index():
    selected_product = None
    recommendations = []
    error = None
    selected_id = None
    
    if request.method == 'POST':
        product_id = request.form.get('product_id')
        
        if product_id:
            try:
                product_id = int(product_id)
                selected_id = product_id
                selected_product, recommendations = get_recommendations(product_id)
                
                if not selected_product:
                    error = "Product not found. Please select a valid product."
            except ValueError:
                error = "Invalid product ID. Please select a product from the list."
        else:
            error = "Please select a product to get recommendations."
    
    return render_template_string(
        HTML_TEMPLATE,
        products=PRODUCTS,
        selected_product=selected_product,
        recommendations=recommendations,
        error=error,
        selected_id=selected_id
    )

if __name__ == '__main__':
    app.run(debug=True, port=5000)