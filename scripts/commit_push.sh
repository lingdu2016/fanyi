#!/usr/bin/env bash
# 用法：commit_push.sh "提交信息" 路径1 路径2 ...
# - 路径存在，或在仓库里已被跟踪（比如被清理掉的目录）时才暂存，删除也会被提交。
# - 用 -f 是因为 .genaiscript/cache 默认被 GenAIScript 写入的 .gitignore 忽略。
set -euo pipefail

MSG="$1"; shift
BRANCH="${GITHUB_REF_NAME}"

git config --global --add safe.directory "${GITHUB_WORKSPACE}"
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"

for p in "$@"; do
  if [ -e "$p" ] || [ -n "$(git ls-files -- "$p" | head -n 1)" ]; then
    git add -A -f -- "$p"
  fi
done

if ! git diff --cached --quiet; then
  git commit -m "${MSG}"
fi

git fetch origin "${BRANCH}"
if [ "$(git rev-list --count "origin/${BRANCH}..HEAD")" = "0" ]; then
  echo "没有需要推送的提交。"
  exit 0
fi

for attempt in 1 2 3; do
  if git pull --rebase --autostash origin "${BRANCH}" && git push origin "HEAD:${BRANCH}"; then
    exit 0
  fi
  echo "推送失败，第 ${attempt} 次重试..."
  sleep 5
done
echo "推送失败" >&2
exit 1
