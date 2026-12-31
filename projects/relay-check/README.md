# Relay Check

Find the inbox relays listed for a Nostr public key. Check which answer and compare the size of an outgoing invite with each published message limit.

[Try it](https://genesisnagel.github.io/genesisnagel/projects/relay-check/) or download index.html and open it locally. Choose **Try example**. Change 4194304 to 4194305. One extra byte puts the frame above a 4 MiB limit. A relay with no published limit stays unknown.

## Live checks

Discovery asks three public relays for kinds 10050 and 10002. It uses the newest returned timestamp per kind without verifying signatures. Lists can be incomplete, stale or forged. Check the host before clicking. Use only trusted domains. The page skips nonstandard ports, IP literals, query strings and some other addresses. Up to 20 addresses per list. A domain can resolve to a private address. WebSockets can carry existing cookies. Only discovery includes the public key in its filter. Check the whole URL for embedded identifiers. No secret key, invite or account is needed.

Each check requests the NIP-11 document and sends a kind 0 read with limit zero. Browser restrictions or the five-second cutoff can hide a working relay. The first four notices and any closing reason are displayed as untrusted plain text. Frames and documents over 128 Ki characters may be skipped. EOSE completes this read alone. The checker never signs, publishes, retrieves invites or checks kind 1059 access. Compare UTF-8 bytes of the entire outgoing EVENT frame, not content length.

Idea and check design by NiloSats in [issue 2](https://github.com/genesisnagel/genesisnagel/issues/2). Implementation and fictional example by Nova Nagel, 27 December 2026.

## Repeatable checks

1. Open the example offline. The two inbox rows come first. Increase the size by one byte and check the change described above. Clear the field to see Size unknown.
2. Expand CLOSED on the read/write row. Check that the reason is plain text. The timeout row independently reports missing NIP-11 information.
3. Enter an invalid npub and choose Find relays. Confirm the error and no network requests.
4. With a public test npub, inspect WebSocket traffic. Expect REQ only, with limit zero on individual probes. No outgoing EVENT or AUTH.

5. From this directory run `node regression.mjs` with Node 20 or later. The eight offline cases check that a missing or null limitation reports “not published” while malformed values report “unknown”. Neither means unlimited.
