#!/usr/bin/env python3
"""
Simple test script to verify SiliconFlow API connection
"""

import asyncio
from openai import AsyncOpenAI
import os

async def test_siliconflow_api():
    print("Testing SiliconFlow API connection...")
    
    # Get API key from environment or config
    api_key = os.getenv("SILICONFLOW_API_KEY", "sk-vtqyldmqfbpoilgigqghtryokxalcfceswjwtnvxqgxexzou")
    base_url = os.getenv("LLM_URL", "https://api.siliconflow.cn/v1")
    model = os.getenv("MODEL", "deepseek-ai/DeepSeek-V3.2-Exp")
    
    print(f"API Key: {api_key[:10]}...")
    print(f"Base URL: {base_url}")
    print(f"Model: {model}")
    
    # Initialize client
    client = AsyncOpenAI(
        api_key=api_key,
        base_url=base_url
    )
    
    try:
        # Test with simple text input
        response = await client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "You are a helpful assistant"},
                {"role": "user", "content": "Hello, how are you?"}
            ],
            temperature=0.7,
            max_completion_tokens=100
        )
        print(f"✅ API call successful!")
        print(f"Response: {response.choices[0].message.content}")
    except Exception as e:
        print(f"❌ API call failed: {e}")

if __name__ == "__main__":
    asyncio.run(test_siliconflow_api())
