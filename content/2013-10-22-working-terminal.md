---
layout: post
title: Working with Terminal
slug: working-terminal
alias: [/working-terminal/bash-vs-zsh-spelling-correction/index.html,/working-terminal/bash-vs-zsh-time/]
lang: en
author: Martin Thoma
date: 2013-10-22 10:40:46.000000000 +02:00
category: Code
tags: Linux, Command Line, Bash, Shell
featured_image: 2011/09/Gnome-Terminal.png
---
I've just switched from [Bash](https://en.wikipedia.org/wiki/Bash_(Unix_shell))
to [ZSH](https://en.wikipedia.org/wiki/Z_shell) because of <a
href="https://github.com/robbyrussell/oh-my-zsh">oh-my-ZSH</a>. I think this is
just the right time to explain the words Shell, command line, Terminal, Bash
and ZSH.

[Terminal](https://en.wikipedia.org/wiki/GNOME_Terminal) is a terminal
emulator, sometimes also called a "terminal window". I work in a window
environment (MATE) and I want to use command line tools within that
environment. So I need a "terminal window":

<figure>
    <a href="../images/2013/10/teriminal-window.jpg"><img src="../images/2013/10/teriminal-window.jpg" alt="Terminal Window with ZSH and Bash" width="299" height="168"></a>
    <figcaption>Terminal Window with ZSH and Bash</figcaption>
</figure>

ZSH and Bash are both Unix shells. A shell is a command line interpreter that
provides a text-based user interface.

Command line describes the textual way you interact with the computer. When
you're in a graphical user interface situation you interact by manipulating
windows with your keyboard/mouse. When you're in a text-based user interface
situation, you interact by entering commands in a line (hence command line).

## Solarized Dark Theme

The [Solarized Dark Theme](http://ethanschoonover.com/solarized) is very good
for command line. It can be installed like this as explained
[here](https://github.com/oz123/solarized-mate-terminal):

```bash
$ git clone https://github.com/oz123/solarized-mate-terminal.git
$ cd solarized-mate-terminal
$ ./solarized-mate.sh dark
```

restart the terminal.


## Oh-my-ZSH Installation
Oh-my-ZSH is a plugin for ZSH. I think this plugin is very good and makes a big
difference to Bash. So when you look at the screenshots below, keep in mind
that this is not a "plain vanilla" zsh.

* Install "<a href="https://github.com/robbyrussell/oh-my-zsh">Oh-my-ZSH</a>"
* Install "<a href="https://github.com/Lokaltog/powerline-fonts">powerline fonts</a>" and change your Terminal font to one of them
* Change your Terminal theme to "agnoster" by setting <code>ZSH_THEME="agnoster"</code> in **~/.zshrc**
* Set your terminal theme to "Solarized Dark" (<a href="https://web.archive.org/web/20130216113941/http://www.mintmate.org/?p=13">description</a>)
* Make ZSH your default Shell in MATE Terminal (<a href="http://askubuntu.com/a/342342/10425">description</a>) and eventually <code>sudo chsh -s /usr/bin/zsh username</code>


## ZSH and Bash
Here are some differences. On the left side is zsh, on the right is bash:

<div class="gallery">
    <figure>
        <a href="../images/2013/10/bash-vs-zsh-cd.png"><img src="../images/2013/10/bash-vs-zsh-cd.png" alt="Bash vs zsh: cd command completion" width="120" height="67" loading="lazy"></a>
        <figcaption>Bash vs zsh: cd command completion</figcaption>
    </figure>
    <figure>
        <a href="../images/2013/10/bash-vs-zsh-git.png"><img src="../images/2013/10/bash-vs-zsh-git.png" alt="Bash vs zsh: Git prompt indicator" width="120" height="67" loading="lazy"></a>
        <figcaption>Bash vs zsh: Git prompt indicator</figcaption>
    </figure>
    <figure>
        <a href="../images/2013/10/bash-vs-zsh-spelling-correction.png"><img src="../images/2013/10/bash-vs-zsh-spelling-correction.png" alt="Bash vs zsh: Spelling correction" width="120" height="67" loading="lazy"></a>
        <figcaption>Bash vs zsh: Spelling correction</figcaption>
    </figure>
    <figure>
        <a href="../images/2013/10/bash-vs-zsh-time.png"><img src="../images/2013/10/bash-vs-zsh-time.png" alt="Bash vs zsh: time command" width="120" height="67" loading="lazy"></a>
        <figcaption>Bash vs zsh: time command</figcaption>
    </figure>
</div>

I like the time command of bash more, but that's it. All other interactions are
either almost the same or better in zsh. I especially like that zsh doesn't
print everything again when you autocomplete with tab. And it also
autocompletes when you make a capitalization error.

I also begin to like the Git-specific prompt indicators:
<figure>
    <a href="../images/2013/10/oh-my-zsh-git-added.png"><img src="../images/2013/10/oh-my-zsh-git-added.png" alt="ZSH 'git add' indicator" width="236" height="42" loading="lazy"></a>
    <figcaption>ZSH 'git add' indicator</figcaption>
</figure>

## Some useful tools

### ack
You might already know `grep`. And if you've worked with it, you
might already have typed something like the following:

```bash
grep --exclude-dir=".svn" "searchterm" *
grep -rI "onlytextSearchterm" .
```

An alternative to `grep` is `ack` (for Ubuntu users: `ack-grep`).
See [beyondgrep.com](http://beyondgrep.com/).

## Windows

It seems to be possible to get something similar (the same?) for Windows. See
[OH MY CYGWIN](https://github.com/haithembelhaj/oh-my-cygwin/blob/master/README.md).
