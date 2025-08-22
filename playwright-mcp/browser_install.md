# browser_install

**Title:** Install the browser specified in the config

**Description:** Install the browser specified in the config. Call this if you get an error about the browser not being installed.

**Parameters:** None

**Read-only:** false

**Type:** destructive

**Capability:** core-install

## Implementation Details

```typescript
const install = defineTool({
  capability: 'core-install',
  schema: {
    name: 'browser_install',
    title: 'Install the browser specified in the config',
    description: 'Install the browser specified in the config. Call this if you get an error about the browser not being installed.',
    inputSchema: z.object({}),
    type: 'destructive',
  },

  handle: async (context, params, response) => {
    const channel = context.config.browser?.launchOptions?.channel ?? context.config.browser?.browserName ?? 'chrome';
    const cliUrl = import.meta.resolve('playwright/package.json');
    const cliPath = path.join(fileURLToPath(cliUrl), '..', 'cli.js');
    const child = fork(cliPath, ['install', channel], {
      stdio: 'pipe',
    });
    const output: string[] = [];
    child.stdout?.on('data', data => output.push(data.toString()));
    child.stderr?.on('data', data => output.push(data.toString()));
    await new Promise<void>((resolve, reject) => {
      child.on('close', code => {
        if (code === 0)
          resolve();
        else
          reject(new Error(`Failed to install browser: ${output.join('')}`));
      });
    });
    response.setIncludeTabs();
  },
});
```

## Usage

This tool installs the browser specified in the configuration. It automatically determines which browser to install based on:
1. The `channel` specified in browser launch options
2. The `browserName` specified in browser config  
3. Falls back to 'chrome' if neither is specified

The tool uses Playwright's CLI to perform the installation and will throw an error if the installation fails.
