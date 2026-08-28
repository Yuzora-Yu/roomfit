import { describe, expect, it } from 'vitest';

import { APP_NAME } from './app-meta';

describe('web workspace', () => {
  it('app metadataと内部パッケージを読み込める', async () => {
    const workspacePackages = await Promise.all([
      import('@roomfit/domain'),
      import('@roomfit/geometry'),
      import('@roomfit/persistence'),
    ]);

    expect(APP_NAME).toBe('RoomFit');
    expect(workspacePackages).toHaveLength(3);
  });
});
