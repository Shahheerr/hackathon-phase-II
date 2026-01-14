// frontend/src/app/api/tasks/[id]/route.ts
// API proxy for individual task operations
import { auth } from "@/lib/server-auth";
import { headers } from "next/headers";
import { NextRequest, NextResponse } from "next/server";

const BACKEND_URL = process.env.BACKEND_URL || "http://localhost:8000";

async function getSessionUser() {
    try {
        const session = await auth.api.getSession({
            headers: await headers(),
        });
        return session?.user || null;
    } catch {
        return null;
    }
}

export async function GET(
    request: NextRequest,
    { params }: { params: Promise<{ id: string }> }
) {
    const user = await getSessionUser();
    if (!user) {
        return NextResponse.json({ detail: "Not authenticated" }, { status: 401 });
    }

    const { id } = await params;

    try {
        const response = await fetch(`${BACKEND_URL}/api/v1/tasks/${id}`, {
            headers: {
                "Content-Type": "application/json",
                "X-User-Id": user.id,
            },
        });

        const data = await response.json();
        return NextResponse.json(data, { status: response.status });
    } catch (_error) {
        return NextResponse.json({ detail: "Backend error" }, { status: 500 });
    }
}

export async function PATCH(
    request: NextRequest,
    { params }: { params: Promise<{ id: string }> }
) {
    const user = await getSessionUser();
    if (!user) {
        return NextResponse.json({ detail: "Not authenticated" }, { status: 401 });
    }

    const { id } = await params;
    const body = await request.json();

    try {
        const response = await fetch(`${BACKEND_URL}/api/v1/tasks/${id}`, {
            method: "PATCH",
            headers: {
                "Content-Type": "application/json",
                "X-User-Id": user.id,
            },
            body: JSON.stringify(body),
        });

        const data = await response.json();
        return NextResponse.json(data, { status: response.status });
    } catch (_error) {
        return NextResponse.json({ detail: "Backend error" }, { status: 500 });
    }
}

export async function DELETE(
    request: NextRequest,
    { params }: { params: Promise<{ id: string }> }
) {
    const user = await getSessionUser();
    if (!user) {
        return NextResponse.json({ detail: "Not authenticated" }, { status: 401 });
    }

    const { id } = await params;

    try {
        const response = await fetch(`${BACKEND_URL}/api/v1/tasks/${id}`, {
            method: "DELETE",
            headers: {
                "Content-Type": "application/json",
                "X-User-Id": user.id,
            },
        });

        if (response.status === 204) {
            return new NextResponse(null, { status: 204 });
        }

        const data = await response.json();
        return NextResponse.json(data, { status: response.status });
    } catch (_error) {
        return NextResponse.json({ detail: "Backend error" }, { status: 500 });
    }
}
