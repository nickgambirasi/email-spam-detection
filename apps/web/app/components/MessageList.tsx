import { Message } from "@/app/lib/types";

export default async function MessageList({ messages }: { messages: Message[]}) {
  return (
    messages ? (
      <ul>
        {messages.map((message) => (
          <li key={message.id}>{message.subject}</li>
        ))}
      </ul>
    ) : (
      <p>No messages found.</p>
    )
  );
}