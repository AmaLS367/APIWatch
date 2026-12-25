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

## A note on AI

_I wrote all the code myself. While learning Python I used AI as a tutor, meaning I’d ask questions and have it explain things to me. Alice (an AI assistant) did help me write and translate this README, though._

## License

[MIT](LICENSE)
