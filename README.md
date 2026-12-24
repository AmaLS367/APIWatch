# APIWatch

_I wrote a little Python utility for checking APIs. So what exactly does it do, and why would you need it in the first place?_

_Say you’ve got a project that uses the APIs of a few different services (AI models, for instance), and one fine day something stops working. You even know exactly what stopped working: you can’t generate images anymore, but you can still generate text just fine._

_Now, what exactly are you going to learn by checking whether the website you generate those images on is up? You already know you can open the site. But if you know where your project actually sends those image generation requests, you can check that particular endpoint (which is just the address you’re sending the request to). And while you’re at it, you might as well check all the others. That’s what I wrote **APIWatch** for._

## How to use it

_First, install the utility itself (you’ll need **Python 3.12** or newer):_

```bash
pip install apiwatch-cli
```

_Or, if you use `uv`:_

```bash
uv tool install apiwatch-cli
```

_Now put the address you want to check after `apiwatch check`:_

```bash
apiwatch check https://example.com
```

_And if you’ve got more than one? Same thing, just separate them with spaces:_

```bash
apiwatch check https://example.com https://github.com
```

![APIWatch running in the terminal](https://raw.githubusercontent.com/AmaLS367/APIWatch/master/docs/assets/screenshot.png)

## So what exactly did we check?

_Let’s go back to those images for a second. You run APIWatch on the very endpoint your project uses to generate images, and here’s what you get:_

```text
ERROR;
url: https://api.example.com/images
status code: 405
```

_That’s it then, we’ve figured out why you can’t generate images, right? No. In fact, you could get the exact same error while your project is generating images just fine. How come? Well, how do you normally ask the API to generate an image? You might send a `POST` request with the prompt, the model and so on in the request body. And what does APIWatch send? A `GET` request. So if that address only accepts `POST` requests, it makes perfect sense for the server to respond with `405 Method Not Allowed`._

_So we did get a response from the server. It even told us what was wrong with our request. What we still don’t know is whether we can actually generate an image. For that we’d have to ask it to generate one. And that’s the difference between `ERROR` and `NETWORK ERROR`:_

- _**`ERROR`** — you got an HTTP response with a status code outside the `200–299` range. That `405` we just got, for instance._
- _**`NETWORK ERROR`** — you couldn’t get a response (a timeout, for instance). You’ll see an error message instead of an HTTP status code._
- _**`SUCCESS`** — you got a status code from `200` through `299`. In this case you’ll also see the response time in milliseconds._

_And if you got redirected to a login page and it was the login page that returned `200`, you’ll get `SUCCESS` too. APIWatch follows redirects and checks the status code of the last response. It doesn’t check what’s in the response._

## What if you’ve got 20 endpoints?

_If each one takes a second to respond and you send a request, wait for a response and only then send the next one, the whole thing will take you about 20 seconds. And if you send all 20 requests without waiting for the previous ones to come back? Ideally, that’s still just one second. Now, if you actually list those 20 addresses separated by spaces, under those same conditions it’ll take you about **two** seconds. Why two? Because by default I’ve limited the number of simultaneous checks to ten. Want all 20 at once? Add `-c 20`._

```bash
apiwatch check -c 20 -t 10 -r 2 https://example.com https://github.com
```

| Option | Default | What it does |
| --- | ---: | --- |
| `-c`, `--concurrency` | `10` | _How many addresses to check at once. With `-c 1` you’ll check them one at a time._ |
| `-t`, `--timeout` | `5` | _The HTTPX timeout in seconds. This isn’t a time limit for the whole command._ |
| `-r`, `--retries` | `0` | _How many times to retry a request after a network error._ |

_And yes, `-r 2` gives you up to **three** attempts (the original one and two retries). APIWatch waits a second before the first retry and two seconds before the second. But if you get that same `405`, or even a `503`, there won’t be any retries. You did get a response, after all._

_If you’re using APIWatch in a script, `check` exits with `0` if all the checks pass and `1` if even one of them fails._

## Running from source

```bash
git clone https://github.com/AmaLS367/APIWatch.git
cd APIWatch
uv sync
uv run apiwatch check https://example.com https://github.com
```

_I used `asyncio` and `HTTPX` for the asynchronous requests and `Rich` to format the terminal output._

## A note on AI

_I wrote all the code myself. While learning Python I used AI as a tutor, meaning I’d ask questions and have it explain things to me. Alice (an AI assistant) did help me write and translate this README, though._

## License

[MIT](LICENSE)
