import Image from "next/image";

async function getHealth() {
    const res = await fetch("http://localhost:8000/health")

    return res.json()
}

export default async function Home() {
  
  const data = await getHealth()

  return (
    <main>
      <h1>incident response platform</h1>
    
      <pre>
        {JSON.stringify(data,null,2)}
      </pre>
    </main>
  )
}
