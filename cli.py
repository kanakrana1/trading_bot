import typer
from typing import Optional
from bot.orders import place_market_order, place_limit_order
from bot.logger import setup_logger

app = typer.Typer()

@app.command()
def trade(
    symbol: str = typer.Option(..., "--symbol"),
    side: str = typer.Option(..., "--side"),
    order_type: str = typer.Option(..., "--order-type"),
    quantity: float = typer.Option(..., "--quantity"),
    price: Optional[float] = typer.Option(None, "--price"),
):
    setup_logger()

    side = side.upper()
    order_type = order_type.upper()

    if side not in ["BUY", "SELL"]:
        typer.echo("Invalid side")
        raise typer.Exit()

    if order_type == "MARKET":
        order = place_market_order(symbol, side, quantity)

    elif order_type == "LIMIT":
        if price is None:
            typer.echo("Price required for LIMIT")
            raise typer.Exit()
        order = place_limit_order(symbol, side, quantity, price)

    else:
        typer.echo("Invalid order type")
        raise typer.Exit()

    typer.echo("\n=== ORDER SUMMARY ===")
    typer.echo(f"Symbol: {symbol}")
    typer.echo(f"Side: {side}")
    typer.echo(f"Type: {order_type}")
    typer.echo(f"Quantity: {quantity}")

    typer.echo("\n=== RESPONSE ===")
    typer.echo(f"Order ID: {order.get('orderId')}")
    typer.echo(f"Status: {order.get('status')}")
    typer.echo(f"Executed Qty: {order.get('executedQty')}")
    typer.echo(f"Avg Price: {order.get('avgPrice')}")

if __name__ == "__main__":
    app()