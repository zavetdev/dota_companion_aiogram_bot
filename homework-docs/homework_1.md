**Dota Companion — Homework**

### 1. Unit Testing

Extend the existing test suite using pytest.

- Cover the main business logic with unit tests.
- Add tests for edge cases.
- Add both positive and negative test scenarios.
- Make sure that all tests pass.

Consider the following scenarios:

- Zero deaths when calculating KDA.
- Zero kills, deaths and assists.
- Negative input values.
- Empty match history.
- A single match in the match history.
- All matches won or all matches lost.
- Invalid input data.

Try to identify additional edge cases independently.

### 2. Data Validation

Improve the reliability of the application by adding input validation.

- Prevent negative values for kills, deaths and assists.
- Ensure that calculated KDA cannot be negative.
- Validate other input fields where necessary.
- Handle invalid data appropriately.
- Write unit tests to verify the validation logic.

Think about where validation should be implemented and which exceptions should be raised.

### 3. OpenDota API Integration

Integrate the application with the OpenDota API to retrieve real Dota 2 match data.

Documentation: https://docs.opendota.com/

Requirements:

- Explore the API documentation.
- Find the endpoints required to retrieve a player's match history.
- Implement a separate API client.
- Retrieve real match data using a player's account ID.
- Convert the API response into the existing application models.
- Reuse the existing statistics calculation logic.
- Handle unsuccessful requests and empty responses.

The application should be able to calculate statistics using real match data instead of only predefined test data.

### 4. Database Integration (Nice to Have)

If you complete all mandatory tasks, try to integrate a database.

- Think about what data should be stored.
- Choose an appropriate database.
- Design a basic database schema.
- Implement data storage and retrieval.
- Try to reuse previously retrieved match data.

This task is optional.

### General Requirements

Follow the agreed Git branching workflow:

1. Create a `feature/*` branch from `main` or `develop`.
2. Create a `task/*` branch from the corresponding feature branch.
3. Implement a specific part of the functionality in the task branch.
4. Create a Pull Request from `task/*` to `feature/*` and add me as a reviewer.
5. Address review comments before merging.
6. Once the entire feature is completed, create a Pull Request from `feature/*` to `main` or `develop` and add me as a reviewer.

Additional requirements:

- Do not commit directly to `main` or `develop`.
- Keep each task branch focused on a specific responsibility.
- Use meaningful branch names and commit messages.
- Make sure all tests pass before requesting a final review.
- Do not merge Pull Requests before approval.
- Be ready to explain your implementation and technical decisions during the next lesson.