# User & Order API

Welcome to the core API. We are currently migrating from our legacy XML-based V1 API to our new JSON-based V2 API. 

## Architecture
We use a layered architecture (Routes -> Services -> DB). Services should have their dependencies injected via their constructors to make testing easier.

## TODOs
- Complete the migration to JWT authentication.
- Fix the performance issues on the dashboard route.
- Improve test coverage (currently only at 40%).