# Stage1 Slack Webhook

Create a Slack workflow that uses a webhook. Figure out how to do this if you don't know how.

You'll need to make sure the variables are setup properly in the workflow:

This is what the example JSON should look like. You'll need to create a variable for each of the variables listed in the JSON structure.
```
{
  "proc_name": "Example text",
  "hostname": "Example text",
  "pid": "Example text",
  "username": "Example text",
  "first_seen": "Example text",
  "arch": "Example text",
  "os": "Example text"
}
```
![Alt text](variables.png)

This is what the message sent to the channel will look like.

```
!!New Stage1 Implant!!
First Seen: first_seen
Hostname: hostname
OS: os
Architecture: arch
Process: proc_name (pid)
```

![Alt text](send-message.png)

This is what the webhook message will look like when implants are created.
![Alt text](message.png)