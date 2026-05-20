# 🤝 Contributing to ReachIQ

Thank you for your interest in contributing to ReachIQ! This document provides guidelines and instructions for contributing to the project.

---

## 📋 Code of Conduct

We are committed to providing a welcoming and inclusive environment. Please:
- Be respectful and professional
- Be patient with new contributors
- Welcome diverse perspectives
- Report inappropriate behavior to maintainers

---

## 🚀 Getting Started

### 1. Fork the Repository
```bash
# Go to https://github.com/prince-up/Smart-outreach
# Click "Fork" button
```

### 2. Clone Your Fork
```bash
git clone https://github.com/YOUR_USERNAME/Smart-outreach.git
cd Smart-outreach
git remote add upstream https://github.com/prince-up/Smart-outreach.git
```

### 3. Create Feature Branch
```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/bug-description
```

### 4. Set Up Development Environment
```bash
# Follow QUICKSTART.md for local setup
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

cd ../frontend
npm install
```

---

## 📝 Contribution Types

### 🐛 Bug Reports
Found a bug? Create an issue with:
- **Title**: Clear, descriptive title
- **Description**: What's the bug?
- **Steps to Reproduce**: How to replicate?
- **Expected Behavior**: What should happen?
- **Actual Behavior**: What actually happens?
- **Environment**: Browser, OS, Python version
- **Screenshots**: If applicable

### ✨ Feature Requests
Want a new feature? Suggest it with:
- **Title**: Clear feature description
- **Motivation**: Why is this needed?
- **Proposed Solution**: How should it work?
- **Alternative Solutions**: Other approaches?
- **Additional Context**: Any other info?

### 📚 Documentation
Improve documentation by:
- Fixing typos and grammar
- Clarifying confusing sections
- Adding examples
- Creating tutorials
- Improving API docs

### 🎨 UI/UX Improvements
Enhance the interface by:
- Improving design
- Better accessibility
- Responsive layouts
- Animation/transitions
- User experience

### 🔧 Code Quality
Help maintain code quality:
- Add tests
- Refactor code
- Improve performance
- Fix security issues
- Update dependencies

---

## 💻 Development Guidelines

### Code Style

#### Python (Backend)
```python
# Follow PEP 8
# Use meaningful variable names
# Add docstrings to functions
# Type hints for functions (optional but appreciated)

def create_user(email: str, username: str, password: str) -> dict:
    """Create a new user with email and password.
    
    Args:
        email: User's email address
        username: Unique username
        password: User's password (will be hashed)
    
    Returns:
        dict: Created user document
    """
    # Implementation
    pass
```

#### JavaScript (Frontend)
```javascript
// Follow standard JavaScript conventions
// Use meaningful variable names
// Add comments for complex logic
// Use const/let, avoid var

// Function comments
/**
 * Fetch user contacts
 * @param {number} skip - Number of items to skip
 * @param {number} limit - Max items to return
 * @returns {Promise<Object>} Contacts data
 */
async function fetchContacts(skip = 0, limit = 50) {
  // Implementation
}
```

### Commit Messages

Write clear, descriptive commit messages:

```
type: Brief description (50 chars max)

Detailed explanation of changes (72 chars per line)
- Bullet points for multiple changes
- Explain why, not just what

Fixes #123
```

**Types**:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style (formatting, etc)
- `refactor`: Code refactoring
- `test`: Adding/updating tests
- `chore`: Maintenance

**Examples**:
```
feat: Add AI email generation feature

- Integrate Gemini API
- Create email generator service
- Add tone customization options
- Add UI for email generation

Closes #45
```

```
fix: Fix CORS error in API requests

- Update CORS allowed origins
- Fix proxy configuration in vite.config.js
- Add environment variable for API URL

Fixes #78
```

### Pull Request Process

1. **Before Starting**
   - Check existing issues/PRs
   - Discuss major changes first

2. **While Developing**
   - Keep commits small and logical
   - Write tests for new features
   - Update documentation
   - Test locally before pushing

3. **Creating PR**
   ```bash
   # Update your fork
   git fetch upstream
   git rebase upstream/main
   
   # Push to your fork
   git push origin feature/your-feature-name
   ```

4. **PR Template**
   ```markdown
   ## Description
   Brief description of changes
   
   ## Type of Change
   - [ ] Bug fix
   - [ ] New feature
   - [ ] Documentation
   - [ ] Code refactor
   
   ## How to Test
   Steps to verify changes
   
   ## Checklist
   - [ ] Code follows style guidelines
   - [ ] Self-review completed
   - [ ] Comments added for complex logic
   - [ ] Documentation updated
   - [ ] Tests added/updated
   - [ ] No new warnings generated
   
   ## Screenshots (if applicable)
   Before/after screenshots
   
   Closes #[issue number]
   ```

### Testing

#### Backend Tests
```python
# backend/tests/test_auth.py
import pytest
from app.services.user_service import UserService
from app.database import MongoDB

@pytest.fixture
def db():
    MongoDB.connect_db()
    yield MongoDB.get_db()
    MongoDB.close_db()

def test_create_user(db):
    service = UserService(db)
    user = service.create_user(
        "test@example.com",
        "testuser",
        "password123"
    )
    assert user["email"] == "test@example.com"
    assert user["username"] == "testuser"

def test_duplicate_email(db):
    service = UserService(db)
    service.create_user("test@example.com", "user1", "pass")
    
    with pytest.raises(ConflictError):
        service.create_user("test@example.com", "user2", "pass")
```

#### Frontend Tests
```javascript
// frontend/src/__tests__/Contacts.test.jsx
import { render, screen, fireEvent } from '@testing-library/react';
import { Contacts } from '../pages/Contacts';

describe('Contacts Page', () => {
  test('renders contacts list', () => {
    render(<Contacts />);
    expect(screen.getByText('HR Contacts')).toBeInTheDocument();
  });

  test('can add new contact', async () => {
    render(<Contacts />);
    fireEvent.click(screen.getByText('Add Contact'));
    expect(screen.getByPlaceholderText('Full Name')).toBeInTheDocument();
  });
});
```

---

## 📂 Project Structure

```
Smart-outreach/
├── backend/
│   ├── app/
│   │   ├── models/           # Keep models organized
│   │   ├── routes/           # API endpoints
│   │   ├── services/         # Business logic
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── middleware/       # Middleware
│   │   └── utils/            # Helper functions
│   ├── tests/                # Unit tests
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/       # Reusable components
│   │   ├── pages/            # Page components
│   │   ├── services/         # API client
│   │   ├── context/          # React context
│   │   ├── __tests__/        # Unit tests
│   │   └── styles/           # CSS files
│   └── package.json
│
└── docs/                      # Documentation
```

---

## 🎯 Areas for Contribution

### High Priority
- [ ] Add email open/click tracking
- [ ] Implement email scheduling
- [ ] Add follow-up campaign system
- [ ] Improve analytics dashboard
- [ ] Add more AI templates
- [ ] Implement rate limiting

### Medium Priority
- [ ] Add user onboarding tour
- [ ] Improve error messages
- [ ] Add more email providers (SendGrid, AWS SES)
- [ ] Add bulk contact export
- [ ] Implement dark mode toggle
- [ ] Add email preview feature

### Low Priority
- [ ] Translation support (i18n)
- [ ] Advanced filtering options
- [ ] Custom branding options
- [ ] Mobile app
- [ ] Browser extension
- [ ] API rate limiting

---

## 🧪 Running Tests

### Backend
```bash
# Install pytest
pip install pytest pytest-cov

# Run tests
pytest

# Run with coverage
pytest --cov=app tests/
```

### Frontend
```bash
# Install testing libraries
npm install --save-dev @testing-library/react @testing-library/jest-dom

# Run tests
npm test

# Run with coverage
npm test -- --coverage
```

---

## 📚 Documentation Standards

### Code Documentation
```python
def function_name(param1: str, param2: int) -> bool:
    """One-line description of what function does.
    
    Longer description if needed. Explain the purpose and behavior.
    
    Args:
        param1 (str): Description of param1
        param2 (int): Description of param2
    
    Returns:
        bool: Description of return value
    
    Raises:
        ValueError: When something is wrong
    
    Example:
        >>> function_name("test", 42)
        True
    """
    pass
```

### README Standards
- Start with clear description
- Include setup instructions
- Add usage examples
- Document API/components
- List dependencies
- Include troubleshooting
- Add contribution info

---

## 🔍 Review Process

1. **Automated Checks**
   - Code style validation
   - Test coverage
   - Build status

2. **Manual Review**
   - Code quality
   - Design review
   - Documentation check
   - Performance impact

3. **Approval**
   - Need at least 1 approval
   - All checks must pass
   - Conflicts must be resolved

4. **Merge**
   - Squash commits if needed
   - Delete branch
   - Close related issues

---

## 🏆 Recognition

Contributors will be recognized in:
- README.md contributors section
- GitHub repository contributors page
- Release notes for major contributions
- Project website (coming soon)

---

## 📞 Getting Help

- **Questions**: Open a discussion in GitHub Discussions
- **Issues**: Check existing issues before creating new ones
- **Contact**: Email maintainers for sensitive topics
- **Discord**: Join our community server (coming soon)

---

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

## 🙏 Thank You!

We appreciate every contribution, no matter how small. Thank you for helping make ReachIQ better!

**Happy Contributing! 🎉**
