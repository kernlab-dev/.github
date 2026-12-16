package app

import (
	"context"
	"testing"
)

func TestRun(t *testing.T) {
	if err := Run(context.Background()); err != nil {
		t.Fatalf("Run: %v", err)
	}
}
