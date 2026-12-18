# デモ用の模擬API

[browser.ts](browser.ts) はデモの起動時に読み込むMSWワーカー。ログイン状態と名簿をタブ単位で保持する。ブラウザ試験も同じワーカーを使用する。テスト専用モックの拡張例は [tests/mocks](../../../tests/mocks/README.md) を参照。
