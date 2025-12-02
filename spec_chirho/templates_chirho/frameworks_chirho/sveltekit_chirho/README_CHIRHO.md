# For God so loved the world that He gave His only begotten Son...
# SvelteKit Framework Conventions

## Directory Structure
Standard SvelteKit structure with chirho suffix for project-created items.

## Key Patterns
[Define project-specific SvelteKit patterns here]

## Redirect Rule
Never put redirects inside try/catch blocks (redirects throw exceptions):
```typescript
// ✅ CORRECT
const result = await saveUser(data);
redirect(303, `/admin-chirho/users-chirho/${result.id}`);

// ❌ WRONG - redirect gets caught!
try {
  redirect(303, `/path`);
} catch (e) { }
```
