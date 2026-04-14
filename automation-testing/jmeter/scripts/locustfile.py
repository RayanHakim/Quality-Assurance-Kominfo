"""
locustfile.py - LOAD TESTING Dinkominfostasandi
Simulasi 1000+ users dengan BATASAN!
"""

from locust import HttpUser, task, between, events, LoadTestShape
import random
import time

# ==================== LOAD TEST SHAPE (BATASAN AUTOMATIC) ====================
class CustomLoadTestShape(LoadTestShape):
    """Batasan: Spawn 1000 users dalam 60 detik, lalu turun bertahap"""
    
    def tick(self):
        run_time = self.get_run_time()
        
        if run_time < 60:  # 60 detik ramp-up
            return (int(run_time * 16.7), 100)  # Spawn ~1000 users
        elif run_time < 300:  # 5 menit steady state
            return (1000, 100)
        elif run_time < 420:  # 2 menit ramp-down
            return (1000 - int((run_time - 300) * 50), 0)
        else:
            return None  # STOP TEST

class DinkominfoUser(HttpUser):
    wait_time = between(2, 5)  # Lebih realistis
    host = "http://127.0.0.1:5000"  # Target eksplisit
    max_requests = 50  # ✅ BATAS PER USER: MAX 50 REQUEST!
    
    def on_start(self):
        """Setup per user dengan batasan"""
        self.request_count = 0
        self.session_data = {
            'user_id': random.randint(1000, 9999),
            'logged_in': False
        }
        print(f"👤 User {self.session_data['user_id']} started")
    
    def on_stop(self):
        """Cleanup"""
        print(f"👋 User {self.session_data['user_id']} finished ({self.request_count} reqs)")
    
    @task(4)  # 40% traffic
    def homepage(self):
        if self.request_count >= self.max_requests:
            return  # STOP jika capai batas
            
        self.request_count += 1
        with self.client.get("/", catch_response=True, name="Homepage") as resp:
            if resp.status_code == 200:
                resp.success()
                print(f"🌐 [{self.session_data['user_id']}] Homepage OK")
            else:
                resp.failure(f"Status {resp.status_code}")

    @task(3)  # 30% traffic  
    def login_page(self):
        if self.request_count >= self.max_requests:
            return
            
        self.request_count += 1
        with self.client.get("/login", catch_response=True, name="Login Page") as resp:
            if resp.status_code in [200, 302]:
                resp.success()
                print(f"🔐 [{self.session_data['user_id']}] Login page OK")
            else:
                resp.failure(f"Status {resp.status_code}")

    @task(2)  # 20% traffic
    def api_health(self):
        if self.request_count >= self.max_requests:
            return
            
        self.request_count += 1
        with self.client.get("/api/health", catch_response=True, name="API Health") as resp:
            if resp.status_code == 200:
                resp.success()
                print(f"⚡ [{self.session_data['user_id']}] API OK")
            else:
                resp.failure(f"Status {resp.status_code}")

    @task(1)  # 10% traffic - HANYA SETELAH LOGIN
    def dashboard(self):
        if self.request_count >= self.max_requests:
            return
            
        # Simulate login first
        if not self.session_data['logged_in']:
            self._do_login()
        
        self.request_count += 1
        with self.client.get("/admin/dashboard", catch_response=True, name="Dashboard") as resp:
            if resp.status_code in [200, 302]:
                resp.success()
                print(f"👨‍💼 [{self.session_data['user_id']}] Dashboard OK")
            else:
                resp.failure(f"Status {resp.status_code}")

    def _do_login(self):
        """Login helper - sekali saja per user"""
        data = {
            'username': f'user{self.session_data["user_id"]}',
            'password': 'password123'
        }
        with self.client.post("/login", data=data, catch_response=True) as resp:
            if resp.status_code in [200, 302]:
                self.session_data['logged_in'] = True
                print(f"✅ [{self.session_data['user_id']}] Login SUCCESS")

# ==================== EVENTS ====================
@events.test_start.add_listener
def on_test_start(environment, **kwargs):
    print("🚀 LOAD TEST STARTED!")
    print("📊 Shape: 1000 users (60s ramp-up, 5min steady, 2min ramp-down)")
    print("⏱️  Total duration: ~7 minutes")
    print("🎯 Target:", environment.host or "http://127.0.0.1:5000")
    print("=" * 60)

@events.test_stop.add_listener
def on_test_stop(environment, **kwargs):
    print("\n⏹️  LOAD TEST FINISHED!")
    print("=" * 60)

@events.request_success.add_listener
def on_request_success(request_type, name, response_time, response_length, **kwargs):
    print(f"✅ {name}: {response_time:.0f}ms")

@events.request_failure.add_listener
def on_request_failure(request_type, name, response_time, response_length, exception, **kwargs):
    print(f"❌ {name}: {response_time:.0f}ms - {exception}")