status=fail
error=Type error: Property 'id' does not exist on type 'Params'
cause=Next.js 15 params is Promise; sync destructure
file=app/products/[id]/page.tsx
fix=type Params = Promise<{ id: string }>; const { id } = await params
cmd=npm run build
