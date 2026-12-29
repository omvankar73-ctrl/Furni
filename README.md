# 🛋️ Furni | Furniture E-Commerce Platform

A full-stack furniture e-commerce platform built with Python and Django, featuring separate buyer and seller dashboards, product management, shopping cart functionality, order processing and Razorpay payment integration.

## 📌 Project Overview

Furni is a Django-based furniture e-commerce application designed to provide a convenient online shopping experience while allowing sellers to manage their furniture products and orders.

The platform provides separate buyer and seller dashboards with role-based authentication and authorization. Buyers can explore furniture products, manage their shopping cart, place orders and make payments, while sellers can manage product listings and handle customer orders.

## 🚀 Key Features

### 👤 User Authentication & Authorization
- User registration and login functionality.
- Role-based authentication for buyers and sellers.
- Separate dashboards based on user roles.
- Access control to protect role-specific functionalities.

### 🛍️ Buyer Dashboard
- Browse available furniture products.
- View product details and information.
- Add and manage products in the shopping cart.
- Place customer orders.
- Manage order-related activities.
- Complete payments through Razorpay test mode.

### 🏪 Seller Dashboard
- Add new furniture products.
- Update existing product information.
- Delete product listings.
- Manage furniture inventory and listings.
- Handle customer orders.

### 🛒 Shopping Cart & Order Management
- Add and remove products from the cart.
- Manage shopping cart items.
- Place customer orders.
- Maintain order-related information.

### 💳 Payment Integration
- Integrated Razorpay payment gateway in test mode.
- Implemented payment processing workflow.
- Connected payment transactions with order processing.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Full-stack web framework |
| Django ORM | Database operations |
| SQLite | Database management |
| HTML5 | Web page structure |
| CSS3 | Styling |
| Bootstrap | Responsive UI |
| JavaScript | Frontend interactions |
| Razorpay | Payment gateway integration |
| Git & GitHub | Version control |

## 🏗️ Application Architecture

Furni follows a role-based application structure with two primary user interfaces.

**Buyer Workflow**

```text
User Registration / Login
          ↓
    Buyer Dashboard
          ↓
   Browse Furniture
          ↓
     Shopping Cart
          ↓
     Place Order
          ↓
  Razorpay Test Payment
          ↓
   Order Management
```

**Seller Workflow**

```text
Seller Login
     ↓
Seller Dashboard
     ↓
Manage Furniture Listings
     ↓
Add / Update / Delete Products
     ↓
Manage Customer Orders
```
## 🔐 Payment Integration

The application integrates Razorpay in test mode to demonstrate the payment workflow.

**Note:** Test mode is intended for development and testing. No real payment transactions are processed.

## 🔮 Future Enhancements

- Product search and category-based filtering.
- Product reviews and ratings.
- Wishlist functionality.
- Improved inventory management.
- Order tracking and notifications.
- Automated backend testing.
- Deployment with production-grade configuration.

## 🎯 Learning Outcomes

- Developed a full-stack Django application.
- Implemented role-based authentication and authorization.
- Worked with Django ORM and database relationships.
- Built e-commerce shopping cart and order workflows.
- Integrated a third-party payment gateway.
- Gained practical experience in backend and frontend integration.

## 👨‍💻 Author

**Om Vankar**

Python Backend Developer

- GitHub: [omvankar73-ctrl](https://github.com/omvankar73-ctrl)

---

*Furni is a full-stack e-commerce development project demonstrating practical implementation of Django, database management, authentication and third-party payment integration.*
