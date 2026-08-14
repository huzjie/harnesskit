# SDK

## Python

```python
from harnesskit_sdk import Client

client = Client("http://localhost:8000", api_key="...")
print(client.health())
result = client.chat("你好", loop="react")
print(result.answer)
```

## TypeScript

```ts
import { Client } from "harnesskit-sdk";

const client = new Client({ baseUrl: "http://localhost:8000" });
const health = await client.health();
const result = await client.chat("你好");
console.log(result.answer);
```
