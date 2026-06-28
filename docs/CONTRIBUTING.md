# Contributing Guide

## Development Workflow

1. **Create Feature Branch**
   ```bash
   git checkout -b feature/watermark-detection-improvement
   ```

2. **Make Changes**
   - Follow code style guidelines
   - Write tests for new features
   - Update documentation

3. **Run Tests & Linting**
   ```bash
   make test
   make lint
   make format
   ```

4. **Commit Changes**
   ```bash
   git commit -m "Add watermark detection improvement"
   ```

5. **Push & Create Pull Request**
   ```bash
   git push origin feature/watermark-detection-improvement
   ```

## Code Style

### Python
- PEP 8 compliance
- Black formatter
- MyPy type checking
- Docstrings for all functions

### TypeScript/React
- ESLint configuration
- Prettier formatting
- TypeScript strict mode
- JSDoc for components

## Testing

- Minimum 80% code coverage
- Unit tests for all functions
- Integration tests for pipelines
- E2E tests for user workflows

## Documentation

- README updates for new features
- API documentation for endpoints
- Architecture diagrams for major changes
- Comments for complex logic

## Performance Guidelines

- GPU acceleration for video processing
- Async/await for I/O operations
- Caching for repeated computations
- Connection pooling for databases

## Security

- Input validation for all endpoints
- SQL injection prevention (SQLAlchemy)
- CSRF protection
- Rate limiting
- Audit logging

## Reporting Issues

Include:
- Clear description
- Steps to reproduce
- Expected vs actual behavior
- System information
- Relevant logs
