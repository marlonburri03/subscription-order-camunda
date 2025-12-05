"""
Test script to verify simulation mode functionality without running Azure Functions
"""
import sys
import os

# Add parent directory to path to import the module
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

# Set simulation mode
os.environ["SIMULATION_MODE"] = "true"

# Import the function
from functions.create_subscription import create_simulated_subscription

def test_simulation_mode():
    """Test simulation mode returns mock subscription data"""
    print("=" * 60)
    print("Testing Simulation Mode")
    print("=" * 60)
    
    subscription_name = "test-portal-jsmith-dev"
    workload = "DevTest"
    
    print(f"\nCreating simulated subscription:")
    print(f"  Name: {subscription_name}")
    print(f"  Workload: {workload}")
    print()
    
    result = create_simulated_subscription(subscription_name, workload)
    
    print("=" * 60)
    print("Simulation Result:")
    print("=" * 60)
    print(f"Success: {result['success']}")
    print(f"Subscription ID: {result['subscription_id']}")
    print(f"Subscription Name: {result['subscription_name']}")
    print(f"Alias Name: {result['alias_name']}")
    print(f"State: {result['state']}")
    print(f"Message: {result['message']}")
    print(f"Simulation Mode: {result['simulation_mode']}")
    print()
    print("Details:")
    print(f"  Provisioning State: {result['details']['properties']['provisioningState']}")
    print(f"  Created Time: {result['details']['properties']['createdTime']}")
    print(f"  Workload: {result['details']['properties']['workload']}")
    print("=" * 60)
    
    # Verify expected values
    assert result['success'] == True, "Expected success to be True"
    assert result['simulation_mode'] == True, "Expected simulation_mode to be True"
    assert result['state'] == "Succeeded", "Expected state to be Succeeded"
    assert subscription_name in result['subscription_name'], "Subscription name mismatch"
    
    print("\n✅ All assertions passed!")
    print("✅ Simulation mode is working correctly!")
    
    return result

if __name__ == "__main__":
    try:
        test_simulation_mode()
    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
