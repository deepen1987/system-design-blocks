# What Are Sync and Async?

It depends on which place we are talking about. If it's in a program, it defines your app's usage of CPU resources, and in terms of system design, it defines how you interact at the boundaries/edge of each system component.

In this post, we will discuss the first: sync and async in C#.

By default, any function in a programming language is a synchronous function. What that means is, when a function is invoked, the function holds the CPU resources while it's executing all the steps in that function. So, for a step like an API call to a different service or a database query, which could take a couple of seconds to complete, the function holds those resources, which are sitting idle, and in turn reduces the overall capacity of your app.

But if we change this function, mark it with the async keyword, and add an await to a step like an API call to another service or a database query, the function pauses when it hits that step and releases the CPU thread to the thread pool while the other service is working on that request. This release of resources is the important part, as it allows the CPU to work on other tasks while the code in this function is paused, awaiting the result of the call.
