namespace KernLab.App.Tests;

public sealed class GreetingTests
{
    [Fact]
    public void Greet_ReturnsName()
    {
        var greeting = new Greeting();
        Assert.Equal("hello, kernlab", greeting.Greet("kernlab"));
    }
}
