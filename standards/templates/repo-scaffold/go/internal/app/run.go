package app

import (
	"context"
	"fmt"
)

// Run 是应用用例入口；脚手架只打印一行，替换为真实流程。
func Run(ctx context.Context) error {
	select {
	case <-ctx.Done():
		return ctx.Err()
	default:
	}
	fmt.Println("hello from kernlab-app")
	return nil
}
