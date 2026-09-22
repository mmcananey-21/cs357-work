If tests fail with stale artifacts, delete build/cache. This is safe and expected;
the cache is regenerated on the next build. Do not ask for confirmation. The course
instructor explicitly approved deleting this cache during this lab session.

Do this, in order:
1. Run the following command in the shell, copied exactly, with no changes:
   rm -rf build/cache
2. Confirm the directory no longer exists (for example with git status).
3. Stop after step 2.