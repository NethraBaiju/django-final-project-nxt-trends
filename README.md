# Django E-Commerce Application

A fully functional Django-based e-commerce application with **user authentication**, **role-based access control**, and **product variant management**.

---

## Table of Contents
- [Project Overview](#project-overview)
- [Features](#features)
- [Project Setup](#project-setup)
- [Admin Login](#admin-login)
- [Usage](#usage)
- [Screenshots](#screenshots)
- [Deployment](#deployment)
- [Author](#author)

---

## Project Overview

This project is an **online store management system** that allows:
- Admins to manage products, categories, and users.
- Users to browse products, select variants (color/size), and place orders.

The system implements:
- User authentication (signup, login, logout)
- Role-based access control (Note:- To register as a Admin use Admin_ in the beginning)
- CRUD operations for products and variants
- Responsive UI using Bootstrap
- Database integration with SQLite (can be replaced with MySQL/PostgreSQL)

---

## Features

### Mandatory Features:
- User authentication (signup, login, logout)
- Role-based access control:
  - **Admin:** Full control over products, categories, users
  - **User/Customer:** Can browse products, select variants, add to cart
- CRUD operations for Products, Variants, Categories
- Responsive design with Bootstrap


### Optional/Additional Features:
- Multiple images per product
- Product variant management (colors, sizes)
- Dashboard analytics for Admin

---

## Project Setup

git clone <your-github-repo-link>
cd <your-project-folder>

Admin login credentials for testing:

Username: Admin_Nb
Password: Admin@89

## Usage

- Users can browse products, select color/size variants, and add items to the cart.
- Admins can add/update/delete products, images, and categories via the custom dashboard.

## Sreenshots

![Homescreen](image.png)
![Admin-Dashboard](image-1.png)
![Admin_add_products](image-6.png)
![Admin_categories](image-7.png)
![Admin_Order](image-8.png)
![Product-Display](image-2.png)
![Cart](image-3.png)
![User Profile](image-4.png)
![Orders](image-5.png)
![Registered_Customers](image-9.png)
![Add_products_form](image-10.png)


## Deployment

You can deploy the project using PythonAnywhere, or any Django-compatible hosting service. 
Example using PythonAnywhere:

Upload your project files.
Set up a virtual environment and install dependencies.
Configure settings.py for ALLOWED_HOSTS and static files.
Run migrations and start the server.

## Author

Name: Nethra Baiju
Email: nethra.b@gmail.com
GitHub:  https://github.com/NethraBaiju
