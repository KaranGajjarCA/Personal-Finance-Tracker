# Personal Finance Tracker

A comprehensive web application for managing personal finances with modern UI, user authentication, and powerful tracking features.

## 🚀 Features

### 🔐 **User Authentication**
- Secure registration and login system
- Personalized dashboards for each user
- Session-based authentication with Flask-Login

### 💰 **Income & Expense Tracking**
- Add income with sources and custom dates
- Add expenses with predefined categories
- Upload receipt photos for expenses
- Date picker for historical entries
- Expense sharing with multiple people

### 📊 **Activity Management**
- Chronological transaction list
- Color-coded income (green) vs expense (red) entries
- Category badges with distinct colors
- Receipt thumbnails display
- Shared expense indicators

### 🎯 **Savings Goals**
- Set savings targets with optional deadlines
- Real-time progress tracking
- Automatic savings plan calculations
- Visual progress bars
- Goal achievement notifications

### 📅 **Subscription Management**
- Track recurring monthly/yearly subscriptions
- Categorize subscriptions
- Renewal date tracking and notifications
- Easy subscription management (add/delete)

### 📈 **Data Visualization**
- Interactive charts with Chart.js
- Multiple visualization types:
  - Bar charts (category spending)
  - Pie charts (expense distribution)
  - Line charts (spending trends)
  - Histograms (amount distribution)
  - Stacked charts (income vs expenses)
- Responsive tabbed interface
- Filter options for date ranges

### 🎨 **Modern UI/UX**
- Bootstrap-based responsive design
- Gradient backgrounds and hover effects
- Font Awesome icons throughout
- Mobile-first approach
- Clean, intuitive navigation

## 🛠️ Technologies Used

- **Backend**: Python Flask
- **Database**: SQLite with SQLAlchemy-style queries
- **Frontend**: HTML5, CSS3, Bootstrap 5, JavaScript
- **Charts**: Chart.js for interactive visualizations
- **Authentication**: Flask-Login
- **Icons**: Font Awesome

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Personal-Finance-Tracker
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install flask flask-login numpy werkzeug
   ```

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the app**
   Open your browser and go to `http://localhost:5000`

## 📱 Usage Guide

### Getting Started
1. **Register** a new account or **Login** with existing credentials
2. **Dashboard** provides overview of income, expenses, and balance
3. **Add Transactions** using the quick action buttons

### Key Features Usage

#### Adding Transactions
- Use date picker to enter past/future transactions
- Select from predefined expense categories
- Upload receipt photos (optional)
- Mark expenses as shared with others

#### Managing Savings Goals
- Set target amounts and deadlines
- View progress with visual indicators
- Get automated savings recommendations

#### Tracking Subscriptions
- Add recurring expenses (Netflix, gym, etc.)
- Receive renewal notifications
- Organize by categories

#### Visualizing Data
- Explore spending patterns with interactive charts
- Switch between different visualization types
- Use tabs for organized chart viewing

## 🔒 Security Features

- Password hashing with Werkzeug
- Session-based authentication
- User-specific data isolation
- Secure file upload handling
- CSRF protection

## 📊 Database Schema

- **users**: User authentication data
- **transactions**: Income and expense records
- **savings_goal**: User savings targets
- **subscriptions**: Recurring payment tracking

## 🎯 Future Enhancements

- Budget planning and alerts
- Expense categorization with AI
- Multi-currency support
- Data export/import features
- Mobile app companion
- Advanced reporting and analytics

## 🤝 Contributing

Feel free to fork the repository and submit pull requests for new features or bug fixes.

## 📄 License

This project is open source and available under the MIT License.