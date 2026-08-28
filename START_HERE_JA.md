# 最初にやること

このZIPを新しいRoomFitリポジトリのルートへ展開してください。

## 1. Skillsを必要ならインストール

```bash
./scripts/install-codex-skills.sh
```

インストールした場合はCodexを再起動します。

## 2. 最初にCodexへ送る指示

```text
Read AGENTS.md and prompts/00-bootstrap.md. Implement only task 000. Verify everything before you finish.
```

## 3. 以後

1タスクずつ進めます。

```text
Use $roomfit-task-execution.
Implement only tasks/010-domain-foundation.md.
Run all required verification before finishing.
```

実装後はレビューします。

```text
Use $roomfit-code-review to review the current changes against the active task and RoomFit invariants. Do not modify code yet.
```

## 一番大事なルール

Codexに「全部一気に作って」と頼まないでください。

RoomFitではUIより先に実寸データの信頼性が重要です。`geometry → domain → 2D interaction → persistence → 3D`という依存関係を崩さず、各タスクのAcceptance Criteriaをテストで固定してから先へ進める構成にしています。
