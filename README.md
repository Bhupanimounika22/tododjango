# Django Todo List Application

A simple and clean todo list application built with Django that allows users to create, read, update, and delete tasks.

## Features

- ✅ Create new todo items
- 📝 Edit existing todo items
- 🗑️ Delete todo items
- 📋 View all todo items
- 🎨 Clean and responsive UI

## Project Structure

```
todo/
├── manage.py              # Django management script
├── project/               # Main project settings
│   ├── __init__.py
│   ├── settings.py        # Django settings
│   ├── urls.py           # Main URL configuration
│   ├── wsgi.py           # WSGI configuration
│   └── asgi.py           # ASGI configuration
├── todolist/             # Todo app
│   ├── models.py         # Database models
│   ├── views.py          # View functions
│   ├── urls.py           # App URL patterns
│   ├── admin.py          # Admin configuration
│   ├── apps.py           # App configuration
│   ├── tests.py          # Test cases
│   ├── migrations/       # Database migrations
│   └── templates/        # HTML templates
│       └── app/
│           ├── index.html
│           └── edit.html
└── venv/                 # Virtual environment
```

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd todo
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**
   
   On macOS/Linux:
   ```bash
   source venv/bin/activate
   ```
   
   On Windows:
   ```bash
   venv\Scripts\activate
   ```

4. **Install dependencies**
   ```bash
   pip install django
   ```

5. **Run migrations**
   ```bash
   python manage.py migrate
   ```

6. **Create a superuser (optional)**
   ```bash
   python manage.py createsuperuser
   ```

7. **Start the development server**
   ```bash
   python manage.py runserver
   ```

8. **Open your browser**
   Navigate to `http://127.0.0.1:8000/` to view the application.

## Usage

### Adding a Todo Item
1. Navigate to the home page
2. Enter your task in the input field
3. Click "Add Todo" to save the task

### Editing a Todo Item
1. Click the "Edit" button next to any todo item
2. Modify the text in the edit form
3. Click "Update" to save changes

### Deleting a Todo Item
1. Click the "Delete" button next to any todo item
2. Confirm the deletion

## Admin Interface

If you created a superuser, you can access the Django admin interface at `http://127.0.0.1:8000/admin/` to manage todo items through the admin panel.

## Development

### Running Tests
```bash
python manage.py test
```

### Creating Migrations
If you modify the models, create new migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Collecting Static Files
```bash
python manage.py collectstatic
```

## Technologies Used

- **Django 4.x** - Web framework
- **Python 3.x** - Programming language
- **SQLite** - Database (default)
- **HTML/CSS** - Frontend templates

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## License

This project is open source and available under the [MIT License](LICENSE).

## Future Enhancements

- [ ] User authentication and personal todo lists
- [ ] Due dates and priorities for tasks
- [ ] Task categories and tags
- [ ] Mark tasks as completed
- [ ] Search and filter functionality
- [ ] API endpoints for mobile apps
- [ ] Dark mode theme
