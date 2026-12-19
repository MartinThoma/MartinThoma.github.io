---
layout: post
title: How to create UML class diagrams
slug: how-to-create-uml-class-diagrams
lang: en
author: Martin Thoma
date: 2012-05-06 20:38:01.000000000 +02:00
category: My bits and bytes
tags: LaTeX, MetaUML, UML
featured_image: 2012/05/UML-thumb.png
---
<h2>UML Editor</h2>
The quickest way is my <a href="../uml-editor-app/">UML Editor</a>: it runs in the browser, so you don't have to install anything. You write the class diagram as Mermaid text or edit it visually, then download it as SVG or PNG. It works offline and your diagram never leaves your browser.

<h2>Dia</h2>
Creating UML diagrams with Dia works like a charm! It provides some default tools. You should simply try it. Dia is a free tool.

Take a look at these screenshots:
<div class="gallery">
    <figure>
        <a href="../images/2012/05/dia-create-class.png"><img src="../images/2012/05/dia-create-class.png" alt="Create a class for a class diagram in Dia" width="231" height="611"></a>
        <figcaption>Create a class for a class diagram in Dia</figcaption>
    </figure>
    <figure>
        <a href="../images/2012/05/dia-class-properties.png"><img src="../images/2012/05/dia-class-properties.png" alt="Edit class properties in Dia" width="676" height="589" loading="lazy"></a>
        <figcaption>Edit class properties in Dia</figcaption>
    </figure>
    <figure>
        <a href="../images/2012/05/dia-association.png"><img src="../images/2012/05/dia-association.png" alt="Customizing associations in Dia" width="454" height="447" loading="lazy"></a>
        <figcaption>Customizing associations in Dia - adding multiplicities is so much easier in Dia than in MetaUML!</figcaption>
    </figure>
    <figure>
        <a href="../images/2012/05/Dia-ClassDiagram.png"><img src="../images/2012/05/Dia-ClassDiagram.png" alt="A quick example for a class diagram created with Dia" width="519" height="104" loading="lazy"></a>
        <figcaption>A quick example for a class diagram created with Dia</figcaption>
    </figure>
</div>

<h2>LaTeX</h2>
I only know MetaUML for creating class diagrams entirely in LaTeX. Does anybody know something different?

Of course, you can include a diagram created with Dia:
<ol>
  <li>Export the diagram as PNG (antialiased)</li>
  <li>Add something like that to your tex-file: \includegraphics[width=180mm]{myDiagramm.png}</li>
</ol>


<h3>MetaUML</h3>
A MetaUML class diagram looks like that in code (saved as myMetaDiagram.mp):

```text
input metauml;
beginfig(1);
	Class.World("World")
		   ("-age: int",
			"#ressources: List")
		   ("+sayHello(): void");

	Class.NoHuman("Human")
		   ("-birthday: Date",
			"-nickname: String",
			"-secret: String")
		   ("+code(language: Language): Program");

	leftToRight(50)(World, NoHuman);
	drawObjects(World, NoHuman);

	link(aggregation)(NoHuman.w -- World.e);
	item(iAssoc)("1")(obj.n     = .2[World.e,NoHuman.w]);
	item(iAssoc)("has >")(obj.n = .5[World.e,NoHuman.w]);
	item(iAssoc)("0..*")(obj.n  = .8[World.e,NoHuman.w]);

endfig;
end
```

You have to execute mpost before you can compile LaTeX. A working example is in this <a href='../images/2012/05/UML.zip'>UML Archive</a>.

It looks like that in your generated PDF file:
<figure>
    <a href="../images/2012/05/MetaUML-class-diagram.png"><img src="../images/2012/05/MetaUML-class-diagram.png" alt="MetaUML class diagram" width="676" height="161" loading="lazy"></a>
    <figcaption>MetaUML class diagram</figcaption>
</figure>

<h2>PlantUML</h2>
<a href="https://plantuml.com/">PlantUML</a> is a text-based alternative to MetaUML. You describe the diagram in a few lines and PlantUML does the layout. Multiplicities and labels of associations are simply written next to the arrow. This is the same diagram as above:

```text
@startuml
class World {
  -age: int
  #ressources: List
  +sayHello(): void
}

class Human {
  -birthday: Date
  -nickname: String
  -secret: String
  +code(language: Language): Program
}

World "1" o-right- "0..*" Human : has >
@enduml
```

You don't have to install anything to try it: The official PlantUML web server has an interactive mode. It shows the text next to the rendered diagram, you change the text and the diagram is redrawn. <a href="https://www.plantuml.com/plantuml/uml/JOyn2y8m48Nt_8gZBjNIeci6SN3eu20uE9_9aGRJ1EvIGSJ_RgCTt1xVyDxt3fAHypG6PGAAm3LniF1I02qwqk1ZdlEAIIHDR4WqdBmKrWW-UmeXrMiDZ-IjUgkbf9z6ZB-Ic-SyM7ngE6AcGg8tzuZZt7t9xAChJCWmvJ_Ic6If3XZTzDKuBMcUEdDoZ6DP-ybMkmfIozuDkOLgstMRQZ7GCA30NXqesdBn0m00">Open this example on plantuml.com</a> to play with it. The diagram is encoded in the URL, so you can share a diagram by sharing the link. From there you can download the diagram as PNG or SVG and include it in LaTeX with \includegraphics.

<figure>
    <a href="../images/2012/05/plantuml-class-diagram.png"><img src="../images/2012/05/plantuml-class-diagram.png" alt="The World/Human class diagram rendered by PlantUML: an aggregation from World (1) to Human (0..*) labeled has" width="513" height="134" loading="lazy"></a>
    <figcaption>The same class diagram, created with PlantUML</figcaption>
</figure>

For a local installation, PlantUML needs Java and Graphviz. Many editors have a plugin with a live preview, too.

<h2>See also</h2>
<ul>
  <li>Wikipedia: <a href="http://en.wikipedia.org/wiki/Class_diagram">Class diagram</a>, <a href="http://en.wikipedia.org/wiki/Dia_(software)">Dia</a></li>
  <li>Dia:  <a href="https://web.archive.org/web/20100130034714/http://www.wspiegel.de/infogk12/oops/dia_einf.html#py16_2">Dia und UML</a></li>
  <li><a href="https://ctan.org/pkg/metauml">MetaUML: Tutorial, Reference and Test Suite</a></li>
  <li>PlantUML: <a href="https://plantuml.com/class-diagram">Class diagram documentation</a></li>
  <li>Freies Magazin, Mai 2012: <a href="http://www.freiesmagazin.de/freiesMagazin-2012-05">Astah &ndash; Kurzvorstellung des UML-Programms</a> (German)</li>
</ul>
