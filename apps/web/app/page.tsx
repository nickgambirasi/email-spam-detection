import { apiUrl } from "./lib/utils";
import { sendMessage } from "./lib/actions";
import { Message } from "./lib/types";
import  MessageList from "./components/MessageList";

export const instant = false;

export default async function Home() {
  const messages: Message[] = await fetch(`${apiUrl}/messages`).then(response => response.json());
  return (
    <div>
      <button onClick={sendMessage}>Receieve Message</button>
      <MessageList messages={ messages }/>
    </div>
  );
}
