import { describe, expect, it } from 'vitest';

describe('@roomfit/geometry workspace', () => {
  it('framework非依存のpackage entry pointを読み込める', async () => {
    const entry = await import('./index');

    expect(entry).toBeDefined();
  });
});
