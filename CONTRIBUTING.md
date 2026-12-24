# Contributing Guidelines

Thank you for contributing to the Service Connection Cost Estimator!

## 1. Branching

- Keep `main` stable.
- Create feature branches from `main` or the latest agreed development branch.
- Use descriptive branch names, such as `feature/cost-estimation` or `fix/api-validation`.

## 2. Commit Messages

Use clear, descriptive commit messages:

- `feat: add connection cost endpoint`
- `fix: correct input validation`
- `docs: update setup instructions`
- `test: add service tests`

## 3. Coding Standards

### Backend (Java / Spring Boot)
- Follow standard Java naming conventions.
- Use PascalCase for class names and camelCase for methods and variables.
- Keep controllers, services, and repositories focused on their responsibilities.
- Validate incoming request data.
- Avoid hardcoding configuration values and credentials.

### Frontend (React / TypeScript)
- Use functional React components.
- Use PascalCase for component names and camelCase for variables and functions.
- Prefer TypeScript types and interfaces for application data.
- Keep components small and reusable.

## 4. Pull Requests

- Open a pull request instead of pushing directly to `main`.
- Link the related issue.
- Explain what changed and why.
- Include relevant test results.
- Fix build errors before requesting review.

## 5. Testing

Run the relevant frontend and backend checks before opening a pull request. Include the commands and results in the PR description.
