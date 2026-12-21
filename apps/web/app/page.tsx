import { apiUrl } from "./lib/utils";

export const instant = false;

export default async function Home() {
  const messages: Message[] = await fetch(`${apiUrl}/messages`).then(response => response.json())
  console.log(messages)
  return (
    <ul>
      {messages.map((message) => (
        <li key={message.id}>{message.subject}</li>
      ))}
    </ul>
  );
}
