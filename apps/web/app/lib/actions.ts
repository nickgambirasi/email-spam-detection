"use server"

import { refresh } from "next/cache";
import { apiUrl } from "./utils";

export async function sendMessage() {
  await fetch(
    `${apiUrl}/messages/simulate-send`,
    { method: "POST" }
  ).then( response => { 
    if (!response.ok) {
      throw new Error(`Status code: ${response.status}\n${response.text()}`);
    }
    return response.json();
  });

  refresh();
}