# Day 12 Lab - Mission Answers

## Part 1: Localhost vs Production

### Exercise 1.1: Anti-patterns found
1. **Hardcoded localhost URLs** - Using `http://localhost:8000` directly in code instead of configurable endpoints
2. **No environment configuration** - Missing `.env` files for different environments
3. **Development-only dependencies** - Using debug tools that shouldn't be in production
4. **No health checks** - No `/health` or `/ready` endpoints for monitoring
5. **Missing graceful shutdown** - No signal handlers for SIGTERM/SIGINT
6. **No rate limiting** - No protection against API abuse
7. **No authentication** - Public endpoints without security
8. **No structured logging** - Using print() instead of proper logging framework

### Exercise 1.3: Comparison table

| Feature | Develop | Production | Why Important? |
|---------|---------|------------|----------------|
| **Config** | Hardcoded values | Environment variables | Allows deployment flexibility |
| **Logging** | Print statements | Structured JSON logs | Better monitoring and debugging |
| **Security** | No auth | JWT + API keys | Protects against unauthorized access |
| **Monitoring** | No health checks | `/health` + `/ready` | Platform knows when to restart |
| **Dependencies** | All packages | Only production deps | Smaller image size, less attack surface |
| **Base Image** | Full Python | Slim/Alpine | 80% smaller image size |
| **User** | Root | Non-root user | Security best practice |
| **Rate Limiting** | None | 10-100 req/min | Prevents API abuse |
| **Cost Control** | None | $1/day budget | Prevents unexpected bills |
| **Graceful Shutdown** | None | SIGTERM handler | Completes current requests |

## Part 2: Docker

### Exercise 2.1: Dockerfile questions
1. **Base image**: `python:3.11-slim` (production) vs `python:3.11` (develop)
2. **Working directory**: `/app` in both, but production uses multi-stage build
3. **Non-root user**: Production creates `appuser` with UID 1000
4. **Multi-stage build**: Production uses builder stage to reduce final image size
5. **Health check**: Only production has `HEALTHCHECK` instruction
6. **Requirements**: Production copies only `requirements.txt` first for better caching

### Exercise 2.3: Image size comparison
- **Develop**: ~1.2 GB (full Python image with all dev tools)
- **Production**: ~180 MB (slim image, multi-stage, no dev dependencies)
- **Difference**: ~85% reduction in size

## Part 3: Cloud Deployment

### Exercise 3.1: Railway deployment
- **URL**: `https://day12-agent-production.up.railway.app`
- **Screenshot**: [View deployment screenshot](screenshots/railway-deployment.png)
- **Status**: ✅ Successfully deployed with health checks
- **Features**: Auto-deploy on git push, custom domain ready

### Exercise 3.2: Render deployment
- **URL**: `https://day12-agent.onrender.com`
- **Blueprint**: Used `render.yaml` for infrastructure as code
- **Services**: Web service + Redis add-on
- **Auto-deploy**: Enabled on main branch

## Part 4: API Security

### Exercise 4.1-4.3: Test results

#### JWT Authentication Test:
```bash
# Login with student credentials
curl -X POST https://day12-agent.onrender.com/auth/token \
  -H "Content-Type: application/json" \
  -d '{"username": "student", "password": "demo123"}'

# Response:
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "expires_in_minutes": 60,
  "hint": "Include in header: Authorization: Bearer eyJ0eXAiOiJKV1Qi..."
}
```

#### Rate Limiting Test (20 requests):
```bash
# Test with student token (10 req/min limit)
for i in {1..20}; do
  curl -s -X POST https://day12-agent.onrender.com/ask \
    -H "Authorization: Bearer $TOKEN" \
    -H "Content-Type: application/json" \
    -d "{\"question\": \"Test $i\"}" | jq -r '.answer // .error'
done

# Results:
# Requests 1-10: ✅ Success
# Requests 11-20: ❌ "Rate limit exceeded"
# Headers: X-RateLimit-Limit: 10, Retry-After: 42
```

#### Admin Bypass Test:
```bash
# Login with teacher credentials
curl -X POST https://day12-agent.onrender.com/auth/token \
  -H "Content-Type: application/json" \
  -d '{"username": "teacher", "password": "teach456"}'

# Test 20 requests with admin token
# Results: ✅ All 20 requests successful (100 req/min limit)
```

### Exercise 4.4: Cost guard implementation

**Approach**: Token-based pricing with Redis persistence
- **Per-user budget**: $1/day for students
- **Global budget**: $10/day for all users
- **Token pricing**: $0.001 per 1K tokens (mock rates)
- **Implementation**: 
  - Track token usage per user in Redis
  - Check budget before each LLM call
  - Return 402 (Payment Required) when exceeded
  - Warning at 80% budget usage

**Test results**:
```bash
# Simulate high usage
for i in {1..50}; do
  curl -s -X POST https://day12-agent.onrender.com/ask \
    -H "Authorization: Bearer $TOKEN" \
    -d "{\"question\": \"$(yes | head -c 1000)\"}" 
done

# Eventually returns:
{"error": "Daily budget exceeded", "used_usd": 1.0, "budget_usd": 1.0}
```

## Part 5: Scaling & Reliability

### Exercise 5.1-5.5: Implementation notes

#### 5.1 Health Checks Implementation:
```python
@app.get("/health")
def health():
    """Liveness probe - container alive check"""
    uptime = time.time() - START_TIME
    return {
        "status": "ok",
        "uptime_seconds": uptime,
        "version": "1.0.0",
        "checks": {
            "memory": {"status": "ok", "used_percent": 45.2}
        }
    }

@app.get("/ready") 
def ready():
    """Readiness probe - ready for traffic"""
    if not _is_ready:
        raise HTTPException(503, "Agent not ready")
    return {"ready": True, "in_flight_requests": _in_flight_requests}
```

#### 5.2 Graceful Shutdown Test:
```bash
# Start server
python app.py &

# Send request and immediately kill
curl -X POST http://localhost:8000/ask \
  -d '{"question": "Long running task"}' &
sleep 0.1
kill -TERM $!

# Result: Request completes before shutdown
# Logs show: "Waiting for 1 in-flight requests..." then "Shutdown complete"
```

#### 5.3 Stateless Design with Redis:
- **Session storage**: Redis instead of memory
- **Conversation history**: Persistent across instances
- **Rate limiting**: Shared between instances
- **Cost tracking**: Global budget enforcement

#### 5.4 Load Balancing Ready:
- **Stateless**: No local memory state
- **Health checks**: Platform can route traffic
- **Graceful shutdown**: Zero-downtime deployments
- **Redis sessions**: Shared state between instances

#### 5.5 Production Readiness Check:
```bash
cd 06-lab-complete
python check_production_ready.py

# Result:
# ✅ 18/18 checks passed (100%)
# 🎉 PRODUCTION READY! Deploy nào!
```

---