# Product Recommendation System

A content-based product recommendation system built with Flask that suggests similar products based on category matching and keyword similarity.

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![Flask](https://img.shields.io/badge/flask-2.0+-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

## 🌟 Features

- **Content-Based Filtering**: Recommends products based on category and description similarity
- **Smart Keyword Matching**: Uses natural language processing to extract and match relevant keywords
- **Modern UI**: Clean, responsive interface built with Tailwind CSS
- **Real-time Recommendations**: Get instant product suggestions based on your selection
- **No Database Required**: Uses in-memory product data for easy setup and testing

## 🎯 How It Works

The recommendation algorithm uses two main factors:

1. **Category Matching (60% weight)**: Products in the same category are prioritized
2. **Keyword Similarity (40% weight)**: Compares descriptive keywords using set intersection and union (Jaccard similarity)

The system calculates a combined similarity score and returns the top 3 most similar products.

## 📋 Requirements

- Python 3.7 or higher
- Flask 2.0 or higher

## 🚀 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/product-recommender.git
   cd product-recommender
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

## 💻 Usage

1. **Start the Flask application**
   ```bash
   python product_recommender.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

3. **Use the application**:
   - Select a product from the dropdown menu
   - Click "Get Recommendations"
   - View the top 3 recommended similar products

## 📦 Product Database

The system includes 7 sample products across 3 categories:

- **Electronics**: Headphones, Fitness Watch, Bluetooth Speaker, USB-C Hub
- **Sports**: Yoga Mat, Running Shoes
- **Accessories**: Laptop Bag

You can easily extend the product list by modifying the `PRODUCTS` list in `product_recommender.py`.

## 🛠️ Customization

### Adding More Products

Edit the `PRODUCTS` list in `product_recommender.py`:

```python
PRODUCTS = [
    {
        "id": 8,
        "name": "Your Product Name",
        "category": "Category",
        "description": "Detailed product description with keywords"
    },
    # Add more products...
]
```

### Adjusting Recommendation Algorithm

Modify the weights in the `calculate_similarity()` function:

```python
# Current: 60% category, 40% keywords
return category_score * 0.6 + keyword_score * 0.4

# Example: Equal weights
return category_score * 0.5 + keyword_score * 0.5
```

### Changing Number of Recommendations

Modify the `n` parameter in the route:

```python
selected_product, recommendations = get_recommendations(product_id, n=5)  # Returns 5 instead of 3
```

## 📁 Project Structure

```
product-recommender/
│
├── product_recommender.py    # Main Flask application
├── requirements.txt          # Python dependencies
├── README.md                 # Project documentation
└── .gitignore               # Git ignore file (optional)
```

## 🤝 Contributing

Contributions are welcome! Here are some ways you can contribute:

1. Add more products to the database
2. Improve the recommendation algorithm
3. Enhance the UI/UX
4. Add unit tests
5. Implement user ratings and collaborative filtering

Please feel free to submit a Pull Request.

## 📝 Future Enhancements

- [ ] Add user authentication and personalized recommendations
- [ ] Implement collaborative filtering
- [ ] Add product images
- [ ] Connect to a real database (SQLite, PostgreSQL)
- [ ] Add product ratings and reviews
- [ ] Implement search functionality
- [ ] Add price comparison features
- [ ] Create an API endpoint for recommendations

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👤 Author

deepanshu sonwane

## 🙏 Acknowledgments

- Built with [Flask](https://flask.palletsprojects.com/)
- Styled with [Tailwind CSS](https://tailwindcss.com/)
- Inspired by content-based recommendation systems used by major e-commerce platforms

## 📞 Support

If you have any questions or run into issues, please open an issue on GitHub.

---

**Note**: This is a demonstration project for educational purposes. For production use, consider implementing proper database management, user authentication, and more sophisticated recommendation algorithms.