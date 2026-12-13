---
layout: post
title: Add a new font to ImageMagick
slug: add-a-new-font-to-imagemagick
lang: en
author: Martin Thoma
date: 2013-03-06 23:15:26.000000000 +01:00
category: Cyberculture
tags: Linux, Typography
featured_image: 2013/03/Imagemagick-logo.png
---
You can list all fonts that are known to ImageMagick by <code>identify -list font</code>. When your font isn't there, but it is installed, you might want to try these steps:

<ul>
  <li><code>sudo updatedb</code></li>
  <li>Download <a href="https://web.archive.org/web/20130303103006/http://www.imagemagick.org/Usage/scripts/imagick_type_gen">imagick_type_gen</a></li>
  <li>Execute it: <code>perl imagick_type_gen > types.xml</code></li>
  <li>Copy the result to the folder where it should be
  <ul>
    <li><code>locate type.xml</code>. That was <em>/usr/lib/ImageMagick-6.5.7/config/type.xml</em> for me</li>
    <li><code>sudo cp type.xml /usr/lib/ImageMagick-6.5.7/config/type.xml</code></li>
  </ul>
  </li>
</ul>

You can find some nice fonts <a href="http://www.losttype.com/browse/">here</a>.
