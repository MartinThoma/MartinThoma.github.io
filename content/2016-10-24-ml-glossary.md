---
layout: post
title: Machine Learning Glossary
slug: ml-glossary
lang: en
author: Martin Thoma
date: 2016-10-24 20:00
category: Machine Learning
tags: Machine Learning, AI
featured_image: logos/ml.png
---
The following is a list of short explanations of different terms in machine
learning. The aim is to keep things simple and brief, not to explain the terms
in full detail.

<figure class="ai-generated">
    <a href="../images/2016/10/ml-glossary.jpg"><img src="../images/2016/10/ml-glossary.jpg" alt="Neural network of connected nodes next to an open dictionary and a magnifying glass over a scatter plot" width="1376" height="768"></a>
    <figcaption>A glossary of machine learning terms.</figcaption>
</figure>

<dl>
    <dt><dfn id="active-learning">Active Learning</dfn></dt>
    <dd>The algorithm gives a pattern and asks for a label.</dd>
    <dt><dfn id="backpropagation">Backpropagation</dfn></dt>
    <dd>A clever implementation of gradient descent for neural networks.</dd>
    <dt><dfn id="bias">Bias</dfn></dt>
    <dd>Bias is a concept which describes a systematic error. A classifier
        with a high bias tends to give one answer more often, no matter what
        the input is. This concept is related to <i>variance</i> and well
        described with the images <a href="https://sebastianraschka.com/blog/2016/model-evaluation-selection-part2.html">here</a>.</dd>
    <dt><dfn id="blstm">BLSTM</dfn>, <dfn id="bilstm">BiLSTM</dfn></dt>
    <dd>Bidirectional long short-term memory (see <a href="https://web.archive.org/web/20160311201723/http://www.di.ufpe.br/%7Efnj/RNA/bibliografia/BRNN.pdf">paper</a> and <a href="https://www.cs.toronto.edu/~graves/asru_2013_poster.pdf">poster</a>).</dd>
    <dt><dfn id="co-training">Co-Training</dfn></dt>
    <dd>A form of semi-supervised learning. Two independent classifiers are
        trained on different labeled datasets. The classifiers are applied to
        the unlabeled data. Data with high confidence will be added to the
        other classifier's data.</dd>
    <dt><dfn id="collaborative-filtering">Collaborative Filtering</dfn></dt>
    <dd>You have users and items which are rated. No user rated everything.
        You want to fill the gaps (see <a href="../collaborative-filtering/">article</a>).</dd>
    <dt><dfn id="computer-vision">Computer Vision</dfn></dt>
    <dd>The academic discipline which deals with how to gain high-level understanding from digital images or videos. Common tasks include image classification, semantic segmentation, detection and localization.</dd>
    <dt><dfn id="curriculum-learning">Curriculum learning</dfn></dt>
    <dd>A method for pretraining. First optimize a smoothed objective and gradually consider less smoothing. So a curriculum is a sequence of training criteria. One might show gradually more difficult training examples. See <a href="http://ronan.collobert.com/pub/matos/2009_curriculum_icml.pdf">Curriculum Learning</a> by Bengio, Louradour, Collobert and Weston for details.</dd>
    <dt><dfn id="curse-of-dimensionality"><a href="../curse-of-dimensionality/">Curse of dimensionality</a></dfn></dt>
    <dd>Various problems of high-dimensional spaces that do not occur in low-dimensional spaces.
        High-dimensional often means several 100 dimensions.</dd>
    <dt><dfn id="dcgan">DCGAN</dfn> (<dfn>Deep Convolutional Generative Adversarial Networks</dfn>)</dt>
    <dd>A GAN whose generator and discriminator are both convolutional networks (using
        strided/transposed convolutions instead of pooling), introduced by Radford, Metz
        and Chintala (2015) as a stable architecture for image generation.</dd>
    <dt><dfn id="dcign">DCIGN</dfn> (<dfn>Deep Convolutional Inverse Graphics Network</dfn>)</dt>
    <dd>A convolutional variational autoencoder whose latent space is disentangled into
        interpretable factors (e.g. pose, lighting), so that varying one latent
        dimension changes only that factor of the rendered image (Kulkarni et al., 2015).</dd>
    <dt><dfn id="dcnn">DCNN</dfn> (<dfn>Doubly Convolutional Neural Network</dfn>)</dt>
    <dd>Introduced in <a href="https://arxiv.org/pdf/1610.09716v1.pdf">this paper</a> (<a href="http://www.shortscience.org/paper?bibtexKey=conf/nips/ZhaiCZL16#martinthoma">summary</a>).

    <b>Note</b> Some people also call <i>Deep Convolutional Neural Networks</i> DCNNs.</dd>
    <dt><dfn id="dnn">DNN</dfn></dt>
    <dd>Deep Neural Network. The meaning of "deep" differs. Sometimes it means at
        least one hidden layer, sometimes it means at least 12 hidden layers.</dd>
    <dt><dfn id="domain-adaptation">Domain adaptation</dfn></dt>
    <dd>A model is trained on dataset $A$. How does it have to be changed to work on dataset $B$?</dd>
    <dt><dfn id="object-detection">Detection in Computer Vision</dfn> (<dfn>Object detection</dfn>)</dt>
    <dd>Object detection in an image is a computer vision task. The input
        is an image and the output is a list with rectangles which contain
        objects of the given type. Face detection is one well-studied example.
        A photo could contain no face or hundreds of them. The rectangles
        can overlap.</dd>
    <dt><dfn id="deep-learing">Deep Learning</dfn></dt>
    <dd>Buzzword. The meaning depends on who you ask / in which year you asked.
        Sometimes it means multi-layer perceptrons with more than $N$ layers
        (some say $N=2$ is already deep learning, others want $N>20$ or nowadays
        $N>100$).</dd>
    <dt><dfn id="discriminative-model">Discriminative Model</dfn></dt>
    <dd>The model gives a conditional probability of the classes $k$, given the
        feature vector $x$: $P(k | x)$.
        This kind of model is often used for prediction.</dd>
    <dt><dfn id="fc7-features">FC7-Features</dfn></dt>
    <dd>Features of an image which was run through a trained neural network.
        AlexNet called the last fully connected layer FC7. However, FC7
        features are not necessarily created by AlexNet.</dd>
    <dt><dfn id="fmllr">FMLLR</dfn></dt>
    <dd>Feature-Space Maximum Likelihood Linear Regression</dd>
    <dt><dfn id="feature-map">Feature Map</dfn></dt>
    <dd>A feature map is the result of a single filter of a convolutional layer
        being applied. So it is the activation of that filter over the given
        input.</dd>
    <dt><dfn id="fine-tuning">Fine-tuning</dfn></dt>
    <dd>See <a href="#pre-training">pre-training</a></dd>
    <dt><a href="https://en.wikipedia.org/wiki/Mixture_model"><dfn id="gmm">GMM</dfn></a></dt>
    <dd>Gaussian Mixture Model</dd>
    <dt><dfn id="gemm">GEMM</dfn> (<dfn>GEneral Matrix to Matrix Multiplication</dfn>)</dt>
    <dd>General Matrix to Matrix Multiplication is the problem of
        calculating the result of $C = A \cdot B$ with $A \in \mathbb{R}^{n \times m}, B \in \mathbb{R}^{m \times k}, C \in \mathbb{R}^{n \times k}$.</dd>
    <dt><dfn id="generative-model">Generative model</dfn></dt>
    <dd>The model gives the relationship of variables: $P(x, y)$.
        This kind of model can be used for prediction, too.</dd>
    <dt><dfn id="gradient-descent">Gradient Descent</dfn></dt>
    <dd>An iterative optimization algorithm for differentiable functions.</dd>
    <dt><a href="https://en.wikipedia.org/wiki/Hidden_Markov_model"><dfn id="hmm">HMM</dfn></a></dt>
    <dd>Hidden Markov Model</dd>
    <dt><dfn id="i-vector">i-vector</dfn></dt>
    <dd>speaker identity vector. See <a href="http://ieeexplore.ieee.org/abstract/document/5545402/">Front-End Factor Analysis for Speaker Verification</a>.</dd>
    <dt><dfn id="mann">MANN</dfn></dt>
    <dd>Memory-Augmented Neural Networks (see <a href="http://rylanschaeffer.github.io/content/research/one_shot_learning_with_memory_augmented_nn/main.html">Blog post</a>)</dd>
    <dt><dfn id="machine-vision">Machine Vision</dfn></dt>
    <dd>Computer vision applied for industrial applications.</dd>
    <dt><a href="https://en.wikipedia.org/wiki/Matrix_completion"><dfn id="matrix-completion">Matrix Completion</dfn></a></dt>
    <dd>See <a href="#collaborative-filtering">collaborative filtering</a>.</dd>
    <dt><dfn id="mllr">MLLR</dfn></dt>
    <dd>Maximum Likelihood Linear Regression</dd>
    <dt><dfn id="mmd">MMD</dfn> (<dfn id="maximum-mean-descripancy">Maximum Mean Discrepancy</dfn>)</dt>
    <dd>MMD is a measure of the difference between a distribution $P$ and a distribution $Q$:

        $$\text{MMD}(F, p, q) = \sup_{f \in F} (\mathbb{E}_{x \sim p} [f(x)] - \mathbb{E}_{y \sim q} [f(y)])$$

    </dd>
    <dt><dfn id="multi-task-learning">Multi-Task learning</dfn></dt>
    <dd>Train a model which does multiple tasks at the same time, e.g.
        segmentation and detection (see <a href="https://arxiv.org/abs/1612.07695">MultiNet</a>).</dd>
    <dt><a href="https://en.wikipedia.org/wiki/Neuroevolution_of_augmenting_topologies"><dfn id="neat">NEAT</dfn></a></dt>
    <dd>Neuroevolution of Augmenting Topologies (see <a href="http://blog.otoro.net/2016/05/07/backprop-neat/">Blogpost</a>).</dd>
    <dt><dfn id="object-recognition">Object recognition</dfn></dt>
    <dd>Classification on images. The task is to decide in which class a given
        image falls, judging by the content. This can be cat, dog, plane or
        similar.</dd>
    <dt><dfn id="one-shot-learning"><a href="https://en.wikipedia.org/wiki/One-shot_learning">One-Shot learning</a></dfn></dt>
    <dd>Learn only with one or very few examples per class. See <a href="http://vision.stanford.edu/documents/Fei-FeiFergusPerona2006.pdf">One-Shot Learning of Object Categories</a>.</dd>
    <dt><a href="https://en.wikipedia.org/wiki/Optical_flow"><dfn id="optical-flow">Optical Flow</dfn></a></dt>
    <dd>Optical flow is defined for two images. It describes how the points in
        one image moved when switching to the second image.</dd>
    <dt><a href="https://en.wikipedia.org/wiki/Principal_component_analysis"><dfn id="pca">PCA</dfn></a></dt>
    <dd>Principal component analysis (short: PCA) is a linear transformation
        which projects $n$ points $\mathbf{x} \in \mathbb{R}^{n \times s}$ with
        $s$ features each on a hyperplane in such a way
        that the projection error is minimal. Hence it is an unsupervised
        method for feature reduction. It simply works by finding a matrix
        $P \in \mathbb{R}^{s \times m}$, where $m \leq s$ can be chosen as small
        as desired.
        </dd>
    <dt><dfn id="pre-training">Pre-training</dfn></dt>
    <dd>

        <ol>
            <li>You have machine learning model $m$.</li>
            <li><i>Pre-training</i>: You have a dataset $A$ on which you train $m$.</li>
            <li>You have a dataset $B$. Before you start training the model,
                you initialize some of the parameters of $m$ with the model
                which is trained on $A$.</li>
            <li><i>Fine-tuning</i>: You train $m$ on $B$.</li>
        </ol>

    </dd>
    <dt><dfn id="regularization">Regularization</dfn></dt>
    <dd>Regularization refers to techniques to make the fitted function smoother. This
        helps to prevent overfitting.<br/>
        Examples: L1, L2, Dropout, Weight Decay in Neural Networks. Parameter $C$ in SVMs.</dd>
    <dt><dfn id="reinforcement-learning">Reinforcement Learning</dfn></dt>
    <dd>Reinforcement learning is a sub-field of machine learning, which focuses
        on the question how to find actions which lead to higher rewards. See
        <a href="../probabilistische-planung/#reinforcement-learning">German lecture notes</a>.</dd>
    <dt><dfn id="self-learning">Self-Learning</dfn></dt>
    <dd>One form of semi-supervised learning, where you train an initial system
        on the labeled data, then label the unlabeled data where the classifier
        is 'sure enough'. After that, you train a new system on all data and
        re-label the unlabeled data. This is iterated.</dd>
    <dt><dfn id="semi-supervised-learning">Semi-supervised learning</dfn></dt>
    <dd>Some training data has labels, but most has no labels.</dd>
    <dt><dfn id="supervised-learning">Supervised learning</dfn></dt>
    <dd>All training data has labels.</dd>
    <dt><dfn id="spatial-pyramid-pooling">Spatial Pyramid Pooling</dfn> (<dfn>SPP</dfn>)</dt>
    <dd>SPP is the idea of dividing the image into a grid with a fixed number
        of cells and a variable size, depending on the input. Each cell computes
        one feature and hence leads to a fixed-size representation of a variable-sized
        input.<br/>
        See <a href="https://arxiv.org/abs/1406.4729v4">paper</a> and <a href="http://www.shortscience.org/paper?bibtexKey=journals/corr/1406.4729">summary</a></dd>
    <dt><a href="https://en.wikipedia.org/wiki/Tf%E2%80%93idf"><dfn id="tf-idf">TF-IDF</dfn></a></dt>
    <dd>TF-IDF (short for Term frequency–inverse document frequency)
        is a measure that reflects how important a word is to a document in a
        collection or corpus.</dd>
    <dt><dfn id="transductive-learning">Transductive learning</dfn></dt>
    <dd>label unlabeled data (the aim here is NOT to find a hypothesis)</dd>
    <dt><dfn id="unsupervised-learning">Unsupervised learning</dfn></dt>
    <dd>No training data has labels.</dd>
    <dt><dfn id="vc-dimension">VC-Dimension</dfn></dt>
    <dd>A theoretical natural number assigned to any classifier. The higher
        the VC dimension of a classifier, the more situations it is able
        to capture (see <a href="http://datascience.stackexchange.com/a/16144/8820">longer explanation</a>, <a href="../machine-learning-1-course/#vc-dimension">German explanation</a>).</dd>
    <dt><dfn id="vlad">VLAD</dfn></dt>
    <dd>Vector of Locally Aligned Descriptors</dd>
    <dt><dfn id="vtln">VTLN</dfn></dt>
    <dd>vocal tract length normalization</dd>
    <dt><dfn id="wrn">WRN</dfn></dt>
    <dd>Wide residual network</dd>
    <dt><dfn id="zero-shot-learning">Zero-Shot learning</dfn></dt>
    <dd>Learning to predict classes, of which no example has been seen during
        training. For example, Flicker gets several new tags each day and they
        want to predict tags for new images. One idea is to use WordNet and
        ImageNet to generate a common embedding. This way, new words of WordNet
        could already have an embedding and thus new image categories could also automatically be classified the right way. See <a href="http://www.cs.cmu.edu/afs/cs/project/theo-73/www/papers/zero-shot-learning.pdf">Zero-Shot Learning with Semantic Output Codes</a> as well as <a href="https://www.youtube.com/watch?v=Pmv5JHKX2y4">this YouTube video</a>.</dd>
</dl>


## See also

* Lectures:
    * [Analysetechniken großer Datenbestände](../analysetechniken-grosser-datenbestaende/)
    * [Informationsfusion](../informationsfusion/)
    * [Machine Learning 1](../machine-learning-1-course/)
    * [Machine Learning 2](../machine-learning-2-course/)
    * [Mustererkennung](../mustererkennung-klausur/)
    * [Neuronale Netze](../neuronale-netze-vorlesung/)
    * [Lokalisierung Mobiler Agenten](../lma/)
    * [Probabilistische Planung](../probabilistische-planung/)
* [Wikipedia](https://en.wikipedia.org/wiki/Main_Page)
* [scholarpedia](http://www.scholarpedia.org/)
* Other
    * [alumni.media.mit.edu](http://alumni.media.mit.edu/~tpminka/statlearn/glossary/)
    * [robotics.stanford.edu](https://web.archive.org/web/20161212095243/http://robotics.stanford.edu/~ronnyk/glossary.html)
    * [ee.columbia.edu](http://www.ee.columbia.edu/~vittorio/Glossary.pdf)
    * [The Machine Learning Dictionary](http://www.cse.unsw.edu.au/~billw/mldict.html)
    * [37steps.com](http://37steps.com/glossary/)
    * [asimovinstitute.org](http://www.asimovinstitute.org/neural-network-zoo/): The Neural Network Zoo
