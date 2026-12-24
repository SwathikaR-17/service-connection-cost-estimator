
## Run the Project Using Docker

### Prerequisites
- Docker Desktop installed and running.
- Git installed.

### Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd service-connection-cost-estimator
   ```

2. Create your environment file:
   ```powershell
   Copy-Item .env.example .env
   ```

3. Open `.env` and configure the database credentials.

4. Build and start the application:
   ```bash
   docker compose up --build
   ```

### Access the Application

- Frontend: http://localhost:3000
- Backend: http://localhost:8080
- Backend Health: http://localhost:8080/actuator/health
- PostgreSQL: localhost:5433

### Stop the Application

Press `Ctrl + C` in the terminal.

To stop and remove containers:
```bash
docker compose down
```

Database data is preserved in the Docker volume.

To remove the database data as well (destructive):
```bash
docker compose down -v
```
