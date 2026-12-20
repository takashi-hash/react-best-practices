#!/bin/sh
set -eu
base=http://127.0.0.1:4317
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
jar="$tmp/cookies"
touch "$jar"
email="learner-$(basename "$tmp")@example.com"
credentials=$(printf '{"email":"%s","password":"Local-demo-only-4729","name":"受講者"}' "$email")

request() {
  label=$1
  expected=$2
  shift 2
  actual=$(curl -sS -o "$tmp/body" -w '%{http_code}' -b "$jar" -c "$jar" \
    -H "Origin: $base" -H 'Content-Type: application/json' "$@")
  printf '%s → HTTP %s\n' "$label" "$actual"
  if [ "$actual" != "$expected" ]; then exit 1; fi
}

request 未ログインで名簿を取得 401 "$base/api/users"
request デモユーザーを登録 200 -d "$credentials" "$base/api/auth/sign-up/email"
request 登録直後のセッションを終了 200 -d '{}' "$base/api/auth/sign-out"
request メールでログイン 200 -d "$credentials" "$base/api/auth/sign-in/email"
request Cookieで名簿を取得 200 "$base/api/users"
cat "$tmp/body"
printf '\n'
cp "$jar" "$tmp/previous-session"
request ログアウト 200 -d '{}' "$base/api/auth/sign-out"
cp "$tmp/previous-session" "$jar"
request ログアウト前のCookieで再取得 401 "$base/api/users"
