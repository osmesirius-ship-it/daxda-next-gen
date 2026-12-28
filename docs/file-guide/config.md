# File guide: config

Layer and governance configuration with its schema.

Descriptions come from each file's own title, docstring or comment where it has one, otherwise from its type or contents. They report what a file says about itself; no claim in them has been verified.

[Back to the repository guide](../REPOSITORY_GUIDE.md)

## config

| File | Description |
|---|---|
| [layers.json](../../config/layers.json) | JSON data with keys: $schema, governance, engine_compatibility_matrix, model_governance, human_gates, layers |
| [layers_schema.json](../../config/layers_schema.json) | JSON data with keys: $schema, title, type, required, additionalProperties, properties |
| [moltbook_agent_credentials.json](../../config/moltbook_agent_credentials.json) | JSON data with keys: platform, api_base, agent_id, agent_name, api_key, claim_url… |

## config/ingress

| File | Description |
|---|---|
| [cloudflared_tunnel.yml](../../config/ingress/cloudflared_tunnel.yml) | Cloudflare Zero Trust Tunnel Configuration for DAXDA.IA |
| [nginx_daxda.conf](../../config/ingress/nginx_daxda.conf) | Nginx Production Reverse Proxy Configuration for DAXDA.IA |

## config/mcp

| File | Description |
|---|---|
| [claude_desktop_mcp.json](../../config/mcp/claude_desktop_mcp.json) | JSON data with keys: _comment, mcpServers |
