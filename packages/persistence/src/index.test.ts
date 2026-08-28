import { describe, expect, it } from 'vitest';

describe('@roomfit/persistence workspace', () => {
  it('package entry pointを読み込める', async () => {
    const entry = await import('./index');

    expect(entry).toBeDefined();
  });
});
