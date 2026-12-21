# Before Topic 14 — 25 minutes

Original preparation; no network tools needed. Read student reading sections 1–10 after the first two tasks. Keep answers hidden until attempted.

1. (4 min) Two people agree to send the characters 0031. List three missing agreements that could cause different interpretations.
2. (4 min) Draw a client and a server with two routers between. Predict who should understand a web request and who only needs forwarding information.
3. (7 min) After reading, label all four TCP/IP layers and give each a different responsibility.
4. (5 min) A phone and laptop must share mailbox read state. Choose a mailbox access protocol and identify the separate outgoing-mail protocol.
5. (5 min) Predict whether capacity reserved for a silent caller is available to a fifth caller in a simple fixed-reservation circuit model. State an assumption.

## Feedback — after attempting
1. Field boundaries, units/meaning, character encoding, message order or reply/error rules; any three explained. A cable alone is not a protocol.
2. The endpoint application understands HTTP. Routers use network addressing/forwarding information; they need not interpret page content. Link packaging changes hop by hop.
3. Application: service exchange; Transport: application endpoints/reliable ordered delivery with TCP; Internet: logical addresses and forwarding across networks; Link: delivery on the current local connection.
4. IMAP for synchronised server-held mailbox state; SMTP for submission/relay. IMAP does not replace SMTP. Offline caches are possible.
5. No: reservation remains committed until released under the stated model. Real service implementations may add mechanisms beyond this simple contrast.

## Bring to class
One uncertainty and a corrected layer diagram. No login, packet capture, downloaded media or live message sending is required. Teachers: use tasks 2 and 3 to group learners for support; these are diagnostic, not official examination questions.
