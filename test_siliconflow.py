#!/usr/bin/env python3
"""
Test script to verify SiliconFlow API connection
"""

import asyncio
from utils.generation_utils import call_siliconflow_with_retry_async

async def test_siliconflow_api():
    print("Testing SiliconFlow API connection...")
    
    # Test content
    content_list = [
        {"type": "text", "text": "Hello, how are you?"}
    ]
    
    # Test config
    config = {
        "system_prompt": "You are a helpful assistant",
        "temperature": 0.7,
        "candidate_num": 1,
        "max_completion_tokens": 100000
    }
    
    try:
        response = await call_siliconflow_with_retry_async(
            model_name="",  # Use default model
            contents=content_list,
            config=config,
            max_attempts=3,
            retry_delay=5,
            error_context="test"
        )
        print(f"✅ API call successful!")
        print(f"Response: {response[0]}")
    except Exception as e:
        print(f"❌ API call failed: {e}")

if __name__ == "__main__":
    asyncio.run(test_siliconflow_api())
