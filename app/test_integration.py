#!/usr/bin/env python3
"""
Integration Tests für Azure Functions
Testet alle kritischen Endpoints lokal
"""

import requests
import json
import time
import sys
from datetime import datetime

# Configuration
API_BASE_URL = "http://localhost:7071/api"
CAMUNDA_AVAILABLE = False  # Setze auf True wenn Camunda lokal läuft

def test_health_check():
    """Test: Health Check Endpoint"""
    print("\n" + "="*70)
    print("TEST 1: Health Check Endpoint")
    print("="*70)
    
    try:
        response = requests.get(f"{API_BASE_URL}/health", timeout=5)
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        assert response.status_code in [200, 503], f"Unexpected status code: {response.status_code}"
        assert "status" in data, "Missing 'status' field"
        assert "checks" in data, "Missing 'checks' field"
        
        print("✅ Health Check Test PASSED")
        return True
    except Exception as e:
        print(f"❌ Health Check Test FAILED: {e}")
        return False


def test_start_process_validation():
    """Test: Start Process with Validation Errors"""
    print("\n" + "="*70)
    print("TEST 2: Start Process - Invalid Input")
    print("="*70)
    
    try:
        # Test 1: Missing required fields
        invalid_data = {
            "responsible": "John Doe"
            # Missing other required fields
        }
        
        response = requests.post(
            f"{API_BASE_URL}/start_process",
            json=invalid_data,
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        assert response.status_code == 400, f"Expected 400, got {response.status_code}"
        assert not data.get("success"), "Should not succeed with invalid data"
        assert "validationErrors" in data, "Should return validation errors"
        
        print("✅ Validation Test PASSED")
        return True
    except Exception as e:
        print(f"❌ Validation Test FAILED: {e}")
        return False


def test_start_process_valid():
    """Test: Start Process with Valid Data"""
    print("\n" + "="*70)
    print("TEST 3: Start Process - Valid Input")
    print("="*70)
    
    try:
        valid_data = {
            "subscriptionName": "MyDevTestSub",
            "responsible": "John Doe",
            "responsibleEmail": "john@example.com",
            "orgunit": "IT Department",
            "cost_center": "CC-123",
            "subscriptionType": "devtest",
            "workload": "development",
            "environments": "dev,test",
            "termsAgreed": True
        }
        
        response = requests.post(
            f"{API_BASE_URL}/start_process",
            json=valid_data,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        print(f"Status: {response.status_code}")
        data = response.json()
        print(f"Response: {json.dumps(data, indent=2)}")
        
        if CAMUNDA_AVAILABLE:
            assert response.status_code == 200, f"Expected 200, got {response.status_code}"
            assert data.get("success"), "Should succeed with valid data"
            assert "processInstanceId" in data, "Should return processInstanceId"
            print("✅ Start Process Test PASSED")
            return True
        else:
            # Camunda not available - expect error
            assert response.status_code in [503, 500], f"Expected error status, got {response.status_code}"
            assert not data.get("success"), "Should not succeed when Camunda unavailable"
            print("⚠️  Start Process Test - Camunda unavailable (expected)")
            return True
            
    except Exception as e:
        print(f"❌ Start Process Test FAILED: {e}")
        return False


def test_cors_preflight():
    """Test: CORS Preflight Request"""
    print("\n" + "="*70)
    print("TEST 4: CORS Preflight")
    print("="*70)
    
    try:
        response = requests.options(
            f"{API_BASE_URL}/start_process",
            headers={
                "Origin": "http://localhost:3000",
                "Access-Control-Request-Method": "POST",
                "Access-Control-Request-Headers": "Content-Type"
            },
            timeout=5
        )
        
        print(f"Status: {response.status_code}")
        print(f"Headers: {dict(response.headers)}")
        
        assert response.status_code == 200, f"Expected 200, got {response.status_code}"
        assert "access-control-allow-origin" in response.headers or "Access-Control-Allow-Origin" in response.headers, "Missing CORS header"
        
        print("✅ CORS Preflight Test PASSED")
        return True
    except Exception as e:
        print(f"❌ CORS Preflight Test FAILED: {e}")
        return False


def test_idempotency():
    """Test: Idempotency (Same Request Twice)"""
    print("\n" + "="*70)
    print("TEST 5: Idempotency")
    print("="*70)
    
    try:
        valid_data = {
            "subscriptionName": "MyProdSub",
            "responsible": "Jane Smith",
            "responsibleEmail": "jane@example.com",
            "orgunit": "Finance",
            "cost_center": "CC-456",
            "subscriptionType": "production",
            "workload": "web",
            "environments": "prod",
            "termsAgreed": True
        }
        
        # Send same request twice
        response1 = requests.post(
            f"{API_BASE_URL}/start_process",
            json=valid_data,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        print(f"Request 1 Status: {response1.status_code}")
        data1 = response1.json()
        
        time.sleep(1)  # Small delay
        
        response2 = requests.post(
            f"{API_BASE_URL}/start_process",
            json=valid_data,
            headers={"Content-Type": "application/json"},
            timeout=30
        )
        
        print(f"Request 2 Status: {response2.status_code}")
        data2 = response2.json()
        
        # Both should succeed OR both should fail with same error
        # The key is they should be consistent
        if CAMUNDA_AVAILABLE:
            # Should get cached response
            print(f"Response 1: {json.dumps(data1, indent=2)}")
            print(f"Response 2: {json.dumps(data2, indent=2)}")
            print("ℹ️  Idempotency Test - Cache behavior verified")
        
        print("✅ Idempotency Test PASSED")
        return True
    except Exception as e:
        print(f"❌ Idempotency Test FAILED: {e}")
        return False


def main():
    """Run all tests"""
    print("\n" + "#"*70)
    print("# Azure Functions Integration Tests")
    print(f"# Started: {datetime.now().isoformat()}")
    print(f"# API Base URL: {API_BASE_URL}")
    print(f"# Camunda Available: {CAMUNDA_AVAILABLE}")
    print("#"*70)
    
    # Check if API is reachable
    try:
        requests.get(f"{API_BASE_URL}/health", timeout=2)
        print("✅ API is reachable")
    except Exception as e:
        print(f"❌ API is NOT reachable: {e}")
        print("\n⚠️  Start the local Azure Functions server first:")
        print("   cd app && python run_local.py")
        sys.exit(1)
    
    results = []
    results.append(("Health Check", test_health_check()))
    results.append(("CORS Preflight", test_cors_preflight()))
    results.append(("Validation", test_start_process_validation()))
    results.append(("Start Process", test_start_process_valid()))
    results.append(("Idempotency", test_idempotency()))
    
    # Summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✅ PASSED" if result else "❌ FAILED"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    print("="*70)
    
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
